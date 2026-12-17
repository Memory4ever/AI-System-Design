# Daily Research — 2023-12-24

**规范：** V3
**窗口：** 2023-12-23 ～ 2023-12-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:26:24+08:00

## 1. 结论

日程与三份同期实榜确认周六来源窗未出现新一期常规 CS 榜；不据此推断其他发布渠道。机构侧纳入并核完 1 个家族：ChatGLM3 微调示例的序列化和类型分支有变化，但这一提交不证明 LoRA adapter 导出和加载闭环。处置为仅报告，不改 Books。历史档案缺口见 §5，独立验收见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 同期研究索引及官方 RSS | 已检查 | 仅所核主题、历史索引和 RSS |
| SRC-ANTHROPIC | Research 200；Anthropic Research/News CDX exact | 受阻 | 需可恢复同期 Research 列表或论文原件 |
| SRC-GOOGLE-AI | Google Research 12 月博客归档，DeepMind 目录及日期查漏 | 受阻 | Google 博客可查，DeepMind 需历史论文切片 |
| SRC-META-AI | 同期博客近右界快照，研究首页和日期补检 | 已检查 | 研究论文总目录不由 Blog 覆盖 |
| SRC-QWEN | Qwen 官方 README News 与主支 22–24 日期切片 | 已检查 | 仅主要项目 |
| SRC-DEEPSEEK | DeepSeek-LLM 与 DeepSeek-Coder 官方主支历史网页，覆盖 BJT 窗两端，均无提交 | 已检查 | 只限两个具名项目日切，不代其他公告 |
| SRC-MOONSHOT | Kimi 当前博客、历史 CDX、官方域精确日期 | 受阻 | 同期目录或项目原文 |
| SRC-TENCENT-HUNYUAN | 按既有暂停，未访问 | 受阻 | 不用于本窗无命中判断 |
| SRC-ZAI | Research、ChatGLM3 主支日切、精确合入和分支文件 | 已检查 | Research 当前目录不代同期总表；只采已核变更 |
| SRC-BYTEDANCE-SEED | 官方目录与 2023 API 论文/博客 US/CN | 受阻 | US 声明 12 实返 11、CN 无明细；不归零 |
| SRC-BAIDU-ERNIE | 博客、历史 CDX、千帆原始逐日版本日志与标准测试原公告 | 受阻 | 缺 ERNIE 研究历史资料；千帆本窗无条目只限该日志 |
| SRC-XIAOMI-MIMO | 小米官方报告确认 2025-04 首发 | 不适用 | 无 |
| SRC-MINIMAX | 现行 MiniMax Research、博客 CDX 和日期补检 | 受阻 | 同期官方目录或直接技术原件 |
| SRC-ARXIV | [当日原件、发现范围和首批筛选](../_sources/daily-20231224/SCREENING.md) | 已检查 | 限常规 CS 期，未把旧榜作为当日新增；非整个互联网覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM3 #643](https://github.com/zai-org/ChatGLM3/pull/643) | 2023-12-23 | 微调示例的权重保存路径按对象类型分流，兼容性不能由文件名判断；2 + 1 + 1 = 4 | 已关闭 | 仅报告 |

## 4. 证据与知识整合

### [ChatGLM3 #643](https://github.com/zai-org/ChatGLM3/pull/643)

[主支合入 174470a](https://github.com/zai-org/ChatGLM3/commit/174470a39343647e2780f8fd9d0edbf4786cdb23) 是 12-23 16:23:33 BJT；[差分 0ffbe4c](https://github.com/zai-org/ChatGLM3/commit/0ffbe4cae8b40b93b24e902b7797d4b3f4bc092a) 不另算发布。修复涉及序列化，虽为局部变化，仍检查合入版的 producer、consumer 和适用类型，不只看 patch 名称。

- [base-model trainer](https://github.com/zai-org/ChatGLM3/blob/174470a39343647e2780f8fd9d0edbf4786cdb23/finetune_basemodel_demo/trainer.py#L39-L49) 仅在解包后是 `PreTrainedModel` 时选择可训练张量、移至 CPU 并用 `safe_serialization=False`；其他对象保存 `state_dict()`，没有按可训练参数过滤。[入口](https://github.com/zai-org/ChatGLM3/blob/174470a39343647e2780f8fd9d0edbf4786cdb23/finetune_basemodel_demo/finetune.py#L106-L138) 则以 CAUSAL_LM 调 `get_peft_model`。以已在当期可用的 [PEFT v0.7.1 mapping](https://github.com/huggingface/peft/blob/v0.7.1/src/peft/mapping.py#L59-L65)、[PeftModel 定义](https://github.com/huggingface/peft/blob/v0.7.1/src/peft/peft_model.py#L87)、[因果模型子类](https://github.com/huggingface/peft/blob/v0.7.1/src/peft/peft_model.py#L1005) 和 [Transformers v4.36.2 unwrap_model](https://github.com/huggingface/transformers/blob/v4.36.2/src/transformers/modeling_utils.py) 定点对照：未被 `.module` 进一步解包的普通 PEFT wrapper 不是 `PreTrainedModel`，不能把节省写入量或 adapter-only 归给这个例子。依赖对照不是环境锁定或运行测量。
- [chat-model trainer](https://github.com/zai-org/ChatGLM3/blob/174470a39343647e2780f8fd9d0edbf4786cdb23/finetune_chatmodel_demo/trainer.py) 的 `save_pretrained` 分支也显式固定 `safe_serialization=False`；[composite prefix loader](https://github.com/zai-org/ChatGLM3/blob/174470a39343647e2780f8fd9d0edbf4786cdb23/composite_demo/client.py#L135-L151) 则仍读 `pytorch_model.bin` 并筛 prefix encoder，只改变设备放置等行为，未改成 LoRA loader。训练前仍有 `breakpoint()`；没有生成产物、运行恢复或量化任何收益，不认定自动化训练、格式安全或端到端兼容。

**Books：仅报告。** [TRAIN-CHECKPOINT / Ch35 的部署交接](../../../../books/part-04-training-system/35-checkpoint.md#deployment-artifact-的完整交接契约) 已明确 base/adapter 身份、merge 状态、目标 runtime 格式和可读不等于行为等价。这则版本事实验证了问题确实存在，但没有新增更一般的发布机制、受控兼容结果或需要修订的章节判断；不改书。

## 5. 缺口与下一步

本窗终态保留项，不支持正面证据、Books 或无遗漏断言；定点重开条件如下：

- [Anthropic Research](https://www.anthropic.com/research)、[DeepMind 论文](https://deepmind.google/research/publications/)、[Kimi Blog](https://platform.kimi.com/blog)、[MiniMax Research](https://www.minimax.io/blog)：在当日停点所列直接入口和日期/档案补查能读到现行目录或有限日期，但缺同日历史研究切片。取得窗口日期明确的官方论文/技术公告或涵盖该日的同期目录时，只重开 §2 对应行；不由旁期博客或项目缺提交代替。
- [Seed API](../_sources/daily-20231224/raw/seed-2023-type1-US.json)：11/12 差额、CN 及 2023 博客缺对象明细。需要带日期的缺失对象、可分页目录或同期原技术公告；只重开 Seed 披露支路。
- [ERNIE 研究入口](https://ernie.baidu.com/blog/zh/) 缺历史研究目录；千帆逐日表及 [ERNIE 官方主支日切](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-12-22&until=2023-12-24)（200、无提交）是独立范围。取得 12-23 研究原件/存档再重开 ERNIE，不重复查已闭合的千帆。
- 混元按授权保持暂停；仅显式恢复后重开 §2 对应行，不借其他来源宣称覆盖。

## 6. 复核

复核者：12-16～12-20 历史 Daily 作者（本日非作者）

结论：通过

复用[首批校准](../_sources/daily-20231224/CALIBRATION.md)的三榜、SOLAR 与百度标准报道两项代表排除；终验抽核早晚榜文件与改正的 SHA-256 一致，核对修订后的 DeepSeek-Coder 主支日期页实际显示无提交。检查来源表和停止范围，未把旧 554 榜位当日内量，也未将未恢复的机构载荷、Seed 差额或暂停源计成零。未独立重跑未变化的各机构历史负结果。

唯一候选 #643 的合入时钟、训练前断点和 prefix 消费端复用校准；另核实际依赖原件中 `PeftModelForCausalLM` 的继承关系和 `unwrap_model` 的 `.module` 条件，支持 §4 的限定，不能推出 LoRA adapter 往返、格式安全或运行收益。核 Ch35 现有部署交接已绑定基座/adapter、merge 和目标 runtime，并区分可加载与行为等价；本项仅是版本事实，认可仅报告、无 Books 写入。未做运行实验。

V3 单报告模式校验通过；该结果只确认结构与可判定一致性。
