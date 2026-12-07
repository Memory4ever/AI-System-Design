# 2025-07-28 Daily：作者证据与主会话复核交接

仅限 2025-07-27 BJT。这里不是独立报告签署；已收到的首批意见见 [CALIBRATION](CALIBRATION.md)，扫描与排除见 [SOURCES](SOURCES.md)，当前采用边界见[日报](../../28/README.md)。

## TRL 制品可复核快照

- 作者正常 GET [PR API](https://api.github.com/repos/huggingface/trl/pulls/3775) 与 [files API](https://api.github.com/repos/huggingface/trl/pulls/3775/files) 均为 HTTP 200。保留[必要原字段投影](TRL_3775_FIELDS.json)，不是完整 API 回包；父复核者端 API 403 不重试。原 PR API 响应 SHA-256 `778c249f277b2f4f8beac1f6fbd0404cdd4d9f3ab11d123cfb72b725a795991e`，原 files 响应 SHA-256 `610aa7bb343daea568c55f6ef277a8f071a3d8a308fdc0caf194badd199b04c1`。可读实际[公开 PR diff](https://github.com/huggingface/trl/pull/3775/files)及[精确 merge](https://github.com/huggingface/trl/commit/03034317d0be0c259c315f5ffad71be138c17d2c)。`merged_at=2025-07-27T12:14:30Z` → 20:14:30 BJT。创建为 07-26；[v0.20.0](https://github.com/huggingface/trl/releases/tag/v0.20.0)页所示 07-29（UTC 字段 04:59:20Z）不是本窗事件。
- 改动范围：`grpo_config.py` 的默认 token/可选 sequence；合入版 trainer 在 [L670](https://github.com/huggingface/trl/blob/03034317d0be0c259c315f5ffad71be138c17d2c/trl/trainer/grpo_trainer.py#L670) 拒绝 Liger + sequence；[L1785](https://github.com/huggingface/trl/blob/03034317d0be0c259c315f5ffad71be138c17d2c/trl/trainer/grpo_trainer.py#L1785) 起可核 old logp 回退、mask、ratio、裁剪、KL 与三种 loss reduction；[L1834](https://github.com/huggingface/trl/blob/03034317d0be0c259c315f5ffad71be138c17d2c/trl/trainer/grpo_trainer.py#L1834) 起核指标分母与 rank reduce。仅核这些接口、文档与新 `test_training_sequence_importance_sampling`，未测其它版本/运行路径。
- 分母手算：假设仅观察已经给定的裁剪布尔值，一条长度 1 的回答全被裁剪，另一条长度 4 的回答全未裁剪；按回答为 1/2，按有效 token 为 1/5。它只隔离观测分母差异，并不是说切换目标后裁剪标记必然保持、模型稳定率改变或代表真实训练日志。

## Books 落位与待复核

**TRAIN-GRPO 已落位，尚未独立写后复核。** 主会话反馈其已独立回读精确 merge 的 trainer L1785～1860 与 L670，随后在 [Ch33「DAPO 之后，各分支继续修改不同约束」](../../../../../books/part-04-training-system/33-grpo.md#dapo-之后各分支继续修改不同约束) GSPO 段后写入两段。作者只读观察到工作树 L1589、L1591 的实际段落、来源标记 `SF-2025-TRL-3775` 及下接 entropy group 分支，未写共享文件，未签写后。余差只在**指标人口与执行路径的验收**，不重复原几何均值与不同 trust region，也不推断当前 TRL 或 GPU 结果。以下作者窄拟稿仅保留作交接轨迹，以实际 Ch33 文字为准：

> 切换 ratio 粒度也会改变可观测量。一次 [TRL 的公开合入](https://github.com/huggingface/trl/commit/03034317d0be0c259c315f5ffad71be138c17d2c)中，sequence 分支先在 completion mask 内求平均 log-ratio，clipping 指标按回答而非有效 token 汇总；再平均各 rank 的本地结果时，也不能当作全局按有效 token 加权。两条长度分别为 1 和 4 的回答，若仅短回答被全裁剪，则按回答和按 token 可分别报告 1/2、1/5。迁移时保留裁剪人口、mask/零有效样本、rank 聚合与 loss reduction 身份，并在实际目标路径重验；当时的 Liger loss 明确拒绝 sequence，不能把兼容性静默回退成算法等价。此处不是稳定性、吞吐或当代版本的保证。

**MegatronApp 仅报告。** [TRAIN-PIPELINE-PARALLEL / Ch38「工程验证」](../../../../../books/part-04-training-system/38-pipeline-parallel.md#工程验证)已分别要求 per-stage F/B 与 idle、稳态、在途 activation、边界 send/recv bytes 和 duration；[「Boundary Communication」](../../../../../books/part-04-training-system/38-pipeline-parallel.md#boundary-communication-在传什么)已把传输是否暴露在关键路径和在途 buffer 取舍分开。本窗只新增有限窗口读数和口径不闭的效率、成本，不改变这些设计判断。更早 F/B 或调度机制不在本窗重复整合；不另拟段落。

## 独立复核待办

1. 复核尚未独立确认的候选证据。TRL 的 `merged_at` 可用原字段核，精确 merge 关键代码已由主会话回读，未核的单测及审阅边界可以独立抽查；MegatronApp 核作者署名原文、较早 PDF 的同核心、三张图和未披露项，确认评分、只采用局部证据及反证。首批已校准的同一判断不重复签。
2. 复核日期/来源停点及外部隔离。抽检覆盖两机构 Research 缺片、两仓库主支代证、三类排除（早公开复述、无新增可核方案、会议日期），建议取 Anthropic、Seed、ERNIE、MiMo、GSPO、MagicGUI、SenseNova/悟能、CORAL；额外查全部具名重要安全/兼容/反证项及 GE 外部日期/原件隔离。仅抽取上述理由样本，不等于已逐条复核全站。
3. 独立写后核 Ch33 两段实际文本、前后衔接、来源标记唯一性及与精确实现的边界；Ch38 保留仅报告。确认本日报作者未写共享正文或移动旧日候选，不把主会话的写入事实或作者读回当成独立写后通过。
4. 由独立复核者在日报 §6 留身份、判断、覆盖及发现/修复；若出现共因错误，只重开受影响集合。机器校验不替代这一签署。
