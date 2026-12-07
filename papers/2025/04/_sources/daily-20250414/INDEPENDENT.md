# 04/14 整日非作者签收

复核者：主线程 Codex（非本日报告作者）。只核北京时间 2025-04-13、UTC `[04-12 16:00,04-13 16:00)`，实际[六节](../../14/README.md)、[来源](SOURCES.md)、[候选及代表排除](DISCOVERY.md)。本窗 1 家族，标准审阅 1，Books 仅报告 1、实写 0。

## 正面候选逐项复核

**Skywork OR1：6 分，标准完成，仅报告。** 重读 [固定首发仓](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/README.md)的 04-13 发布声明与 [固定 Math-7B 卡](https://huggingface.co/Skywork/Skywork-OR1-Math-7B/blob/33731701b9dc7d5510effd440d5b1518be393f14/README.md)的发布、训练和评价段；实解析 PR #2 创建 13:11:29Z、13:13:43Z 合入该 SHA、卡 09:56:48Z。技术家族首发归窗是联合依据，不将任何 commit 时间命名为精确首公开。后续五月论文不用于本窗配置证明。

独立读 [EntController](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/trainer/ppo/core_algos.py#L56)、[DP actor 的指标和 loss](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/workers/actor/dp_actor.py#L203)、[训练器](https://github.com/SkyworkAI/Skywork-OR1/blob/30dbe1d6db2e9092d5e4dea9545daa21fe1ffe01/verl/trainer/ppo/ray_trainer.py#L1095)及适配开关。mask 下 `-mean(old_log_probs)` 随有限样本、评分与采样分布变，不能与当前词表熵认作同变量；更新在已有 batch 的度量后，影响后续步，policy loss 减去当前词表熵的系数化项。低于 target 增系数并开启，达到/高于 target 减并关闭，均限幅；默认 `adaptive_entropy.enabled` 为 False，不代表构建权重所用实际配置或硬约束求解。当前代码足以支持观察／执行分责，不需为副作用另估算法结果。

同读首发 [曲线与实际表](EVIDENCE.md#skywork-or1-首发受限证据)：前者同次训练 8K→16K→32K、AIME24 avg@8，后者 avg@32；LiveCodeBench 为具名题期 avg@4，Math-7B 未超过同系列 7B-Preview，32B-Preview 并非三项全胜。不拼 Pass@k，不把更长训练窗、题筛和适配的作用归给唯一控制器。首发表未披露完整运行和同预算开关比较；保估计量差、未验证因果及 rollout、归约、推理和显存账。实读 `TRAIN-GRPO` [Ch33 采样 surprisal 与全分布熵段](../../../../../books/part-04-training-system/33-grpo.md#L517)及后面有历史的 controller 段，已明确统计量、feedback 时钟、loss 控制、正确性和完整训练费用。此实现（固定步长＋门开关）不与其他方法等同；不据未受控效果重复写书。

## 来源与排除样本

- **arXiv。** 实读、算哈希：04-13 实际原榜 2,078,465 B、`527106076a4448d50ccd633403052db6aca9cf547e5a981b639621e3de1ae0b0`，仍是 Friday 04-11 399/50/257；04-14 后榜 335/51/261。98 次归档记录不是新批数；前后 EDT 换算只签例行公告，不当机构全网结论。宽表无当日候选，未扩大到两侧扫描。
- **非入选样本。** 独立重算 RSS，本窗三条北京时间 08:00 的产品用法在 Projects、Market Research、Canvas 的实际官方正文中未给新机制；它们不是零发现。[GLM-Z1 固定初树](https://huggingface.co/api/models/zai-org/GLM-Z1-Rumination-32B-0414/tree/159cb0baac)仅模板、04-14 正式更新另计，不把后出的模型下载量倒推为当窗已发布。Seed 论文与技术切片读真实数组，首稿与转述卡分开；DolphinGemma 的实际方向不纳项目，日期还在窗后。其余排除为上述教学、日期或同核机制样本，未签未抽取的全量历史。
- **补足 Anthropic 的可执行目录查验。** 实读已有原件缓存：[Research 04-12 07:34:55Z](https://web.archive.org/web/20250412073455id_/https://www.anthropic.com/research) 370,069 B 和 [04-19 01:10:54Z](https://web.archive.org/web/20250419011054id_/https://www.anthropic.com/research) 370,139 B 的实际最新 `publishedOn` 均 04-08 15:00Z；[News 04-20 00:28:20Z](https://web.archive.org/web/20250420002820id_/https://www.anthropic.com/news)有 04-09 17:00Z／04-15 16:35Z 卡；[Engineering 04-07 23:10:33Z](https://web.archive.org/web/20250407231033id_/https://www.anthropic.com/engineering) 250,792 B 与 [04-25 15:15:10Z](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering) 247,933 B 实卡给 03-20／04-18 相邻边界。精确窗档空不否定这些真实切片的夹界；限三路可见目录，作者应同步为此范围的已检查，不宣称全历史。
- **覆盖边界。** 逐行核实 14 个固定源、一个表外固定家族；Google Pubs 的年排序与 FAIR、Z.ai、百度、MiniMax 历史切片均只保真实已得范围；混元用户未授权续查。需要当日可定日真实机构目录或具名实质原件才定点重开，Skywork 如欲扩成收益归因须当时开闭与同预算完整资料。不用于正面证据、Books 或无遗漏断言。未以此中断其它可做项。

**整日语义验收通过**，按上列实际范围。待作者同步 §1/§2/§5/§6、核完成态 V3；不另签 Books 写入、模型训练或未读取的侧路。
