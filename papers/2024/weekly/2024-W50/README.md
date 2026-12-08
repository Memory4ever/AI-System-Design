# Weekly Research — 2024-W50

**规范：** V3
**窗口：** 2024-12-08 ～ 2024-12-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:18:00+08:00

## 1. 结论

本周只纳入 verl v0.1 相对 RC 的一项确版适配：rollout 必须与已安装引擎匹配。MCP 资源模板 handler 在前一周已经交付，Sakana NAMM 的技术内容也已有 Daily 处置，不重计。本周不改 Books。

## 2. 来源覆盖

汇编日 2024-12-15，逐份已验 Daily：[12-09](../../12/09/README.md)、[12-10](../../12/10/README.md)、[12-11](../../12/11/README.md)、[12-12](../../12/12/README.md)、[12-13](../../12/13/README.md)、[12-14](../../12/14/README.md)、[12-15](../../12/15/README.md)。七份前一日窗及 §6 通过已核；只复用其真实覆盖和[按需触发](../_sources/DAILY_TRIGGERS.md)。新增走[机构档](../_sources/INSTITUTIONS.md)、[A 正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[B 正式对象](../_sources/RELEASES_B.md#2024-12)和[四个本窗 PyPI 分发](../_sources/PYPI.md#2024-w50)，不扩大范围。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 7 | 已检查 | 保留各日原件、时间与覆盖范围 |
| SRC-ANTHROPIC | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 7 | 已检查 | 保留各日原件、时间与覆盖范围 |
| SRC-GOOGLE-AI | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 7 | 已检查 | 保留各日原件、时间与覆盖范围 |
| SRC-META-AI | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 4／受阻 3 | 受阻 | 沿各日 §2/5 的同期入口限制，不记零材料 |
| SRC-QWEN | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 7 | 已检查 | 保留各日原件、时间与覆盖范围 |
| SRC-DEEPSEEK | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 7 | 已检查 | 保留各日原件、时间与覆盖范围 |
| SRC-MOONSHOT | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 6／受阻 1 | 受阻 | 沿各日 §2/5 的同期入口限制，不记零材料 |
| SRC-TENCENT-HUNYUAN | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：受阻 7 | 受阻 | 只在用户明确恢复后定点重开 |
| SRC-ZAI | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：受阻 7 | 受阻 | 沿各日 §2/5 的同期入口限制，不记零材料 |
| SRC-BYTEDANCE-SEED | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 7 | 已检查 | 保留各日原件、时间与覆盖范围 |
| SRC-BAIDU-ERNIE | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 4／受阻 3 | 受阻 | 沿各日 §2/5 的同期入口限制，不记零材料 |
| SRC-XIAOMI-MIMO | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：不适用 7 | 不适用 | 仅限当时未公开的该发布线 |
| SRC-MINIMAX | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：受阻 7 | 受阻 | 沿各日 §2/5 的同期入口限制，不记零材料 |
| SRC-ARXIV | [每日实际切片](../_sources/DAILY_REUSE.md#2024-w50)：已查 7 | 已检查 | 保留各日原件、时间与覆盖范围 |
| SRC-MISTRAL | 官方 News 旧档至 11-18 并用跨年 Release Notes 对照 | 已检查 | 限所链原件，未见本窗新增具名技术差额 |
| SRC-AI2 | Research offsets 81/90/99/108 跨年；Papers 2024 年页和限定主题 | 已检查 | 年页年份不能确定首公开 |
| SRC-BLACK-FOREST-LABS | 官 sitemap 四件 2024 原稿及 08-01 机构公开起点 | 已检查 | Research 末尾 2025，未以此断言 2024 零材料 |
| SRC-PHYSICAL-INTELLIGENCE | 官方研究夹界 10-31 π₀ 至次年 FAST | 已检查 | 限目录可见及具名原件，不重报窗前 π₀ |
| SRC-WORLD-LABS | 官 Research 12-02 原型及次年 09-16 | 已检查 | 12-02 在前一窗，不把后来产品归本周 |
| SRC-SSI | Updates 09-04 融资与次年更新夹界 | 受阻 | 缺本窗具名技术原件及实际公开时钟 |
| SRC-REFLECTION-AI | Blog 实际公开卡止于 2025-08，Newsroom 更晚 | 受阻 | 缺同期官方技术归档 |
| SRC-AMI-LABS | 官方公开启动为 2026-03-10 | 不适用 | 限本项目 |
| SRC-THINKING-MACHINES | Connectionism 到 2025-09、News 到 2025-10 | 受阻 | 缺同期技术条目或明确的更晚官方起点 |
| SRC-PRIME-INTELLECT | 官方 Blog 可见跨年切片；11-29 INTELLECT-1 已在 W48，右邻次年 01-06 | 已检查 | 只限可查公开记录 |
| SRC-SAKANA-AI | [本周具名 NAMM 官博](https://sakana.ai/namm/) 与同核 arXiv v1/v3、日级证据去重 | 已检查 | 12-10 官博不重置 10-18 v1 或 12-09 v3 的已验归属 |
| SRC-RECURSIVE | 官网走出 stealth、首批技术记录都是 2026 年 | 不适用 | 限该公开研究线 |
| SRC-MIND-LAB | 具名 Updates 2025-12-01 公开介绍 | 不适用 | 不套母机构研究 |
| SRC-SAND-AI | Research 末尾三条到 2025-04-21，两个具名仓 release 档 | 受阻 | 缺可定日的当期机构原件 |
| SRC-EVERMIND | 官方 Blogs 2025-11-18 最早实际可见 | 受阻 | 缺本窗自有研究制品 |
| SRC-METR | 官方 Research 2023-07-31～2025-01-31 夹界，读普通评价主题 | 已检查 | 不读风险任务操作或实现 |
| SRC-PYTORCH | A 第 1 页共 71 对象且末页；本周正式对象及所核 PyPI 分发零件 | 已检查 | 限正式发布与包，不代仓库提交 |
| SRC-MEGATRON-LM | A 一页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-DEEPSPEED | A 两页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-VERL | A 一页结束；本周正式 v0.1；同日 rc2/0.1 PyPI 两件 | 已检查 | 不把包、正式对象或 RC 当同一钟 |
| SRC-VLLM | A 两页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-SGLANG | A 一页至末页；本周正式对象与所核 PyPI 分发零件 | 已检查 | 限已核正式对象和分发，并非整仓提交 |
| SRC-TRITON-LANGUAGE | A 一页至末；未见当窗正式对象，PyPI 无本窗具名件 | 受阻 | 只接同期可定日的旧 tag 发布原件，不用提交时钟 |
| SRC-FLASHINFER | B 四页 100/100/100/91 至末，本窗无正式对象 | 已检查 | 限官方 Release 层 |
| SRC-NCCL | B 首末一页 20 条，历史档与分发另记；具名旧对象 404 | 受阻 | 同期原始发行时钟才重开 |
| SRC-HF-TRANSFORMERS | B 三页 100/100/89 至末，4.47.0 在 W49，4.47.1 在 W51，本窗正式/包无件 | 已检查 | 不推整个仓无变化 |
| SRC-KSERVE | B 一页 64 条到底及本窗分发无件 | 已检查 | 限这两条发行渠道 |
| SRC-RAY | B 两页 100/39 至末，本窗正式/包无件 | 已检查 | 2.40.0 在 W49 |
| SRC-MCP | B 规范/Python SDK 各 1 页、TS SDK 3 页至末；本窗 Python v1.1.1、v1.1.2 与同日分发 | 已检查 | SDK API 与协议 revision 分开 |
| SRC-OPENREVIEW | 七份 Daily 实际触发，已查 4／受阻 3；逐日依[触发原件](../_sources/DAILY_TRIGGERS.md) | 受阻 | 沿原日期/修订/访问停点，不打开暂停入口 |

## 3. 候选与判断

只保留独立复核通过的同家族修订；MCP 维护发行在 §4 作排除说明。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [verl v0.1](https://github.com/verl-project/verl/releases/tag/v0.1) | 2024-12-12 | 重要修订：按实际 vLLM 版本选择配套 rollout executor、并行状态与权重装载路径；[W44 原 RC 家族](../2024-W44/README.md#4-证据与知识整合)，不重复评分 | 深入完成 | 仅报告：确版 integration matrix，Ch31/32 的 policy 版本与采样所有权不变 |

## 4. 证据与知识整合

### MCP Python SDK：维护发布，不再列候选

[v1.0.0](https://github.com/modelcontextprotocol/python-sdk/blob/v1.0.0/src/mcp/types.py#L385-L395) 已声明资源模板请求与回应；北京 12-04 的 [v1.1.0](https://github.com/modelcontextprotocol/python-sdk/blob/v1.1.0/src/mcp/server/__init__.py#L234-L245) 已实际挂上低层 handler 和结果封装，见 [W49](../2024-W49/README.md#4-证据与知识整合)。本窗 [v1.1.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.1) 仍有该 handler，但相邻版本差额是依赖下限与打包维护；v1.1.2 北京 12-13，[确切差分](https://github.com/modelcontextprotocol/python-sdk/compare/v1.1.1...v1.1.2.diff) 改 CLI 参数解析（Click → `argparse`）及 `sse-starlette` 依赖下限。这些不改变模板处理机制或协议，不计候选，不改 Ch83。

### [verl v0.1](https://github.com/verl-project/verl/releases/tag/v0.1)

正式 UTC 12-11T16:14:55；rc2、正式包先上传（16:00:32.131779、16:10:40.665995 UTC），都落北京 12-12。[#33](https://github.com/verl-project/verl/pull/33.diff)及[确版分派](https://github.com/verl-project/verl/blob/v0.1/verl/third_party/vllm/__init__.py)在已安装包精确为 0.6.3 时导入成套的 LLM/LLMEngine 和并行状态；旧 0.3.1/0.4.2/0.5.4 分支保留，不在支持表的版本走抛错路径。[确版 executor](https://github.com/verl-project/verl/blob/v0.1/verl/third_party/vllm/vllm_v_0_6_3/llm_engine_sp.py#L354-L408)在 CUDA 路径选择 SPMD executor，world size 1 另有 dummy HF 装载条件，权重同步与 offload 交 executor。较旧适配器的 [#9](https://github.com/verl-project/verl/pull/9.diff)也不再另选通用单卡 executor，不等新 PPO、任意训练/Serving layout 可共享或 rollouts 得到新权重的时序保证。协议、单步输出、更新前后权重与后端兼容仍要按配套版本验；未跑历史 GPU 环境。[Ch31](../../../../books/part-04-training-system/31-rlhf.md)及[Ch32](../../../../books/part-04-training-system/32-ppo.md)保旧策略记录、消费和训练目标，各版本实例留报告。

### 跨日复用与排除

[Sakana 12-10 NAMM 官博](https://sakana.ai/namm/)的同核训练/记忆概念在 [10-19 Daily](../../10/19/README.md#4-证据与知识整合)，本轮较早且确版的 v3 差额已在 [12-10 Daily](../../12/10/README.md#an-evolved-universal-transformer-memory)：原公告时钟为 12-09，H100 B=1 的部分配置节省 KV 驻留却更慢，保原 Books owner 和证据上限。官网的说明不再计论文或部署收益。verl v0.1 列出的单控制器目录移位和示例不是训练算法差额；不从镜像、示例或接口可用推资源利用率。

## 5. 缺口与下一步

**可继续处理：** 无。MCP 首次交付归属与 PyTorch A 分页的作者修订已由非作者定点回读并确认。

**本窗终态保留项：** 日级历史缺口按原日期、原身份和对应 §5 所指定的同期一手原件定点重开，混元及已明确暂停的论坛不重试。旧 NCCL 仅接具名同期正式发布或厂商确版原件；Triton 旧 tag 需与该制品绑定的同期公开时钟，现有正式对象空结果不证未发布。机构不全的档案需同窗带日期和机构署名的研究原件。上述范围不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Codex（本周非作者）
结论：通过

初轮发现的两处已由作者修订，本轮定点回读通过：§3 已移除 MCP 候选，§4 将模板 handler 归回 [W49 v1.1.0](../2024-W49/README.md#4-证据与知识整合)，本窗 v1.1.1 仅记依赖下限／打包维护，v1.1.2 仅记 CLI 与依赖维护；§2 的 PyTorch 与 [A 实取清单](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)一致，为 p1 共 71 个对象、末页。未改任何原有日期。

复用初轮独立实查：逐份回读 12-09～12-15 七份 Daily 的路径、北京时间窗口与独立回执，原 OpenReview 触发为 4 查／3 受阻；核对共享 A/B 实际停点并定点重取三个正式对象、四个 PyPI 首件的时钟。verl v0.1 的正式对象与 rc2／稳定包均落北京 12-12；对读 W44 的 v0.1rc 和本窗确版，原 RC 无 0.6.3 分支，本窗 #33 增 0.6.3 CUDA SPMD 适配，#9 只取旧 0.4.2／0.5.4 单卡 executor 改动。作为 W44 同族重要修订、不重复评分、仅报告成立；不推 PPO 改法、时序保证或通用布局兼容，未运行历史 GPU。高信号排除核两份 MCP 相邻差分及 NAMM 的 v1／v3、两份 Daily 和代码／数据履历，未见本窗制品内容修订，不重列；抽核 NCCL 具名 404、Triton 裸 tag 的恢复边界，不重扫历史源或声称无遗漏。无 Books 写入。V3 结构校验通过，不代语义验收。
