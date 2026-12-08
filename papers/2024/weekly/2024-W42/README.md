# Weekly Research — 2024-W42

**规范：** V3
**窗口：** 2024-10-13 ～ 2024-10-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:53:06+08:00

## 1. 结论

10-20 汇编，复用七份已经验收的 Daily。三个家族均已深入审阅：vLLM 同族补版撤掉旧 block manager，并补一条交错窗口模型的兼容路径；PyTorch 原型把 attention 的分数改写与块可跳过性分开；SGLang 按 batch 和后端条件切换实验性稀疏 decode。PyTorch 的接口区分已整合 Ch49 并通过独立写后复核，其余仅作为版本实例。KServe 相关 controller 已在较早 RC，Triton 同名分发不证明 descriptor 机制新增。整周已通过独立验收。

## 2. 来源覆盖

[本窗 Daily](./_sources/EVIDENCE.md#日级复用)逐份对齐[共享映射](../_sources/DAILY_REUSE.md#2024-w42)。不重抓，来源与时钟分别结算。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 检查 3 日，4 日历史范围保留 | 受阻 | 同期 News/Research |
| SRC-ANTHROPIC | 7 日有具名 SDK/档案切片 | 受阻 | 缺同期完整日档 |
| SRC-GOOGLE-AI | 7 日定点与现行目录 | 受阻 | 恢复带日研究原件 |
| SRC-META-AI | 7 日 FAIR 当期具名与目录边界 | 受阻 | 不以精选或相邻条目代日档 |
| SRC-QWEN | 检查 2、受阻 5 | 受阻 | 同期具名技术页或目录 |
| SRC-DEEPSEEK | 检查 1、受阻 6 | 受阻 | 同期研究/项目公告 |
| SRC-MOONSHOT | 7 日官方可见切片 | 已检查 | 限已经登记执行范围 |
| SRC-TENCENT-HUNYUAN | 保持暂停 | 受阻 | 仅用户授权 |
| SRC-ZAI | 7 日有旧入口边界 | 受阻 | 同期有日期研究档 |
| SRC-BYTEDANCE-SEED | 7 日字节实体/分页原记录 | 受阻 | 同期缺实体/可定日原文 |
| SRC-BAIDU-ERNIE | 7 日产品/技术入口相分 | 受阻 | 同期非产品技术原件 |
| SRC-XIAOMI-MIMO | 复用公开线起点 | 不适用 | 限 MiMo |
| SRC-MINIMAX | 7 日同期索引不足 | 受阻 | 一方旧技术页或日档 |
| SRC-ARXIV | 检查 3、4 日保原榜或可见度限制 | 受阻 | 不以 DOI/后榜填同期榜，不用 Catchup |
| SRC-MISTRAL | [机构切片](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)，Ministral 当期产品/8B 工件沿 10-17 日报 | 已检查 | 3B 工件按日报授权止点，不重访问 |
| SRC-AI2 | Papers 主题范围与 Research 历史切片 | 已检查 | 收录年份不作首公开 |
| SRC-BLACK-FOREST-LABS | 官网可列 2024 公开公告 | 已检查 | 所见范围非全年历史穷尽 |
| SRC-PHYSICAL-INTELLIGENCE | 官研可见最旧 10-31 | 受阻 | 待同期机构稿 |
| SRC-WORLD-LABS | 09-20 News 与 12-02 早期技术演示分开 | 受阻 | 缺当期完整可定日档 |
| SRC-SSI | 官页和 09-04 Updates 边界 | 受阻 | 同期研究档 |
| SRC-REFLECTION-AI | 官方列表到 2025-08 | 受阻 | 待同期技术稿 |
| SRC-AMI-LABS | 2026-03-10 明示公开启动 | 不适用 | 不追成员前身 |
| SRC-THINKING-MACHINES | Research/News 最早可见 2025 | 受阻 | 同期可定日原件 |
| SRC-PRIME-INTELLECT | 10-11 INTELLECT-1 开训窗前，11-29 完成窗后 | 已检查 | 不改开训/交付角色 |
| SRC-SAKANA-AI | 官博年内英日重复和具名工作 | 已检查 | 不开暂缓科学操作主题 |
| SRC-RECURSIVE | 公开启动在 2026 | 不适用 | 限官方发布线 |
| SRC-MIND-LAB | 公开研究线见 2025-12-01 | 不适用 | 不倒推母机构前史 |
| SRC-SAND-AI | Research 最旧 2025-04-21 | 受阻 | 同期机构源或正式发布 |
| SRC-EVERMIND | 官博最早可定位 2025-11-18 | 受阻 | 同期资料或可定日公开起点 |
| SRC-METR | 共享可见一般评测切片 | 已检查 | 不取风险细节 |
| SRC-PYTORCH | [A 正式清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)，v2.5.0 正式 10-18、包首件 10-17 | 已检查 | 只核原型确版 |
| SRC-MEGATRON-LM | A 末页本窗无对象 | 已检查 | 限正式 Release |
| SRC-DEEPSPEED | A p1–2，0.15.2→0.15.3 夹界 | 已检查 | 邻版不上移 |
| SRC-VERL | A 末页最早 11-01 v0.1rc | 已检查 | 只闭该列表 |
| SRC-VLLM | A 核 v0.6.3 与 post1 同族差额 | 已检查 | 包、正本时钟不作各一次计分 |
| SRC-SGLANG | A 无本窗正式对象；0.3.4 官方 wheel 主动验证 | 已检查 | 限包实际代码，不造 GitHub release |
| SRC-TRITON-LANGUAGE | 3.1.0 包首件 10-15，core.py 与 3.0.0 定点对照 | 受阻 | 缺独立正式时钟或其它本窗确证的机制差额 |
| SRC-FLASHINFER | [B 的 10 月切片](../_sources/RELEASES_B.md#2024-10)本窗无对象 | 已检查 | 限正式对象 |
| SRC-NCCL | B 的旧具名 release 正常恢复为 404 | 受阻 | 厂家同一版本的同期公开时钟 |
| SRC-HF-TRANSFORMERS | B p1–3，4.45.2→4.46.0 夹界 | 已检查 | 限同列表 |
| SRC-KSERVE | B v0.14.0 正式 10-16，相关控制器与 10-03 RC1 一致 | 已检查 | 稳定版身份不重列机制 |
| SRC-RAY | B p1/2，本窗无正式对象 | 已检查 | 非提交扫描 |
| SRC-MCP | 协议与 SDK 的注册入口，本窗无实际发布对象 | 受阻 | 早期公开时钟不确，不往后定为从不存在 |
| SRC-OPENREVIEW | 10-18 日报 1 次受阻，4 日未触发 | 受阻 | 两个验证页和 DPE 旧稿按原日恢复 |
| 补检：[PyPI](https://pypi.org/) | [六个分发](../_sources/PYPI.md#2024-w42)按首件 BJT 复用 | 已检查 | 不代官方发布与实现 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.6.3](https://github.com/vllm-project/vllm/releases/tag/v0.6.3) | 2024-10-15 | 10-18 同族 post1 移除旧 block manager、引入交错窗口的消费条件；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md) 的 KV 块管理及 `INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md) 的确版运行边界；仅保报告实例 |
| [PyTorch v2.5.0](https://github.com/pytorch/pytorch/releases/tag/v2.5.0) | 2024-10-18 | FlexAttention 原型分开 score 处理和块稀疏掩码；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) SPLAT 后与 Review notes；独立 POST 通过，按意见微调首句并自读 |
| [SGLang 0.3.4](https://pypi.org/project/sglang/0.3.4/) | 2024-10-19 | Double Sparsity decode 的批门槛及稠密分流；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 区分稀疏访问、物理驻留与回退；仅保确版实例 |

## 4. 证据与知识整合

### [vLLM v0.6.3](https://github.com/vllm-project/vllm/releases/tag/v0.6.3)

post1 [#8704](https://github.com/vllm-project/vllm/pull/8704.diff)去掉 v1，不等“v2 才出现”；确版工厂仍区分 `selfattn` 与 `placeholder`，不再提供旧版切换。[#9414](https://github.com/vllm-project/vllm/pull/9414.diff)在所核兼容分支识别按层窗口，禁用滑窗实现、忽略窗口列表中的 `None`，用最小非空窗口限制推导长度。因此模型公告的长度不能代这条消费路径的长度；配置处理也不表示实际执行完整交错滑窗。未运行模型或测试其他后端。

### [PyTorch v2.5.0](https://github.com/pytorch/pytorch/releases/tag/v2.5.0)

原型 FlexAttention 的 BlockMask 与逐个 score 修改的函数有独立接口。前者允许低层跳过满足规则的整块，后者改写参与计算的分数；仅在 score 上置禁值，不能由此承诺已经跳过同一块访存。块掩码构造成本、部分块、形状、编译与真实后端仍须验；不以接受 Python 函数就推普适 kernel 性能或数值。

### [SGLang 0.3.4](https://pypi.org/project/sglang/0.3.4/)

固定官方 wheel 中，显式配置才走 Double Sparsity backend；decode 若 `min_seq_len < heavy_token_num` 或 `max_seq_len < threshold`，整批回到稠密。该实现拒绝 CUDA Graph；不能从逻辑稀疏推出全局 KV 驱逐或线上 SLO。证据为[经独立校验 SHA 的 wheel 实际分支](./_sources/EVIDENCE.md#窗内对象及限定)，不是包索引推断。

### 跨日与排除

Ministral 当期 8B 配置、域许可和公告复用 10-17 已验记录。KServe 0.14.0 本地缓存控制器与 RC1 的相关文件逐字相同，不把稳定标签重复写成机制。Triton 3.1.0 wheel 与词法入口的时间/身份各自有界，不从它补 descriptor 首发。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，整周独立验收见 §6。

**本窗终态保留项：** 当期日榜、KG-ICL/TransAgent、DPE 与 3B 工件停止点沿原日报 §5；只由正常可取得的同期原件、当期公开时钟或明确恢复授权定点重开。机构、Triton 裸 tag、NCCL 老档不可据当代空页或 404 倒推。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者、非写入者）
结论：通过

核 10-14～10-20 七份 Daily、10-18 OpenReview 实际触发以及正式发布和分发两钟；实读 vLLM #8704 移除 deprecated block manager 与 #9414 的交错窗口 min length 兼容支路，PyTorch Flex 原型两类入参，SGLang 官方 wheel SHA、CUDA Graph 拒绝及短行触发整批稠密的反例。定点复核 KServe RC1 和 stable 相关 controller SHA 一致、Triton 固定 core.py 两版 SHA 一致，均不推整版无变化；Ministral 已验同周日报不重列。实际回读 Ch49 修改后正文、SPLAT 和稀疏收缩两侧与独立末注，保持数值掩码、跳块与实际访存分开，独立写后通过。V3 一致性校验通过；未执行历史环境。
