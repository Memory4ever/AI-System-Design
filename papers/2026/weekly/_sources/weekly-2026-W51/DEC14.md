# W51：北京 2026-12-14 日频缺窗回执

这是 W51 中唯一需要从日频原始入口补的自然日。已验收日报各自覆盖其上一日，不把 `12/15/README.md` 的缺失解释为 12-15 没有材料，不创建独立日报。机构来源和原件见周报 §2–4。

## arXiv 定点入口

官方上周日 20:00 EST 对应本窗 09:00。下表的网页 `recent?show=2000` 可在一页恢复官方 Mon, 14 Dec 2026 的完整新稿／跨列日期段，**不含 replacement**；各类数量仅是列表位置，可跨分类相同。OAI-PMH 用同日 `from=until=2026-12-14`、`metadataPrefix=arXivRaw` 和对应 `set=cs:cs:<二级类别>`；[实取 cs.DC 示例](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&set=cs%3Acs%3ADC&from=2026-12-14&until=2026-12-14)。十二组都到无续页，OAI 条目有重复和非公告元数据改动，不是日期段论文数量。

| 官方列表 | New+Cross 实取 | 该日末项（基础编号） | OAI 条目 |
| --- | ---: | --- | ---: |
| [cs.CL](https://arxiv.org/list/cs.CL/recent?show=2000) | 112 | 2612.17434 | 141 |
| [cs.LG](https://arxiv.org/list/cs.LG/recent?show=2000) | 243 | 2612.17352 | 368 |
| [cs.DC](https://arxiv.org/list/cs.DC/recent?show=2000) | 37 | 2612.17357 | 50 |
| [cs.AI](https://arxiv.org/list/cs.AI/recent?show=2000) | 268 | 2612.11173 | 370 |
| [cs.CV](https://arxiv.org/list/cs.CV/recent?show=2000) | 167 | 2612.17386 | 263 |
| [cs.RO](https://arxiv.org/list/cs.RO/recent?show=2000) | 90 | 2612.17373 | 138 |
| [cs.AR](https://arxiv.org/list/cs.AR/recent?show=2000) | 13 | 2612.18092 | 24 |
| [cs.PL](https://arxiv.org/list/cs.PL/recent?show=2000) | 7 | 2612.17460 | 8 |
| [cs.OS](https://arxiv.org/list/cs.OS/recent?show=2000) | 2 | 2612.18011 | 3 |
| [cs.PF](https://arxiv.org/list/cs.PF/recent?show=2000) | 7 | 2612.17629 | 10 |
| [cs.IR](https://arxiv.org/list/cs.IR/recent?show=2000) | 23 | 2612.17357 | 32 |
| [cs.MA](https://arxiv.org/list/cs.MA/recent?show=2000) | 15 | 2612.17436 | 32 |

先查模型状态与位置、训练/后训练、并行与内存、运行/验证/调度、Agent 记忆检索与可恢复状态、多模态流、生成/世界模型与闭环动作，读可影响决策的完整题摘，再按原件审关键节。宽榜仅用于找对应主题和交叉候选，不把全条目转为全文队列。

## 准入与查重的代表反例

- [量化稀疏设计](https://arxiv.org/abs/2612.18252v1)主要是把剪枝写成候选位宽，拟采用命题没有新增在线状态或匹配的运行/质量边界；[时空实体索引](https://arxiv.org/abs/2612.18693v1)主要组合现有两路查询，未检查新 owner/state 保证。
- [纠正策略](https://arxiv.org/abs/2612.19034v1)把自动重试和干预包在同一流程，比较未分开新报告与动作库；[预测子目标](https://arxiv.org/abs/2612.18243v1)的真实未来是 oracle 参照，不能作线上状态交接新证据。
- [生命周期分类](https://arxiv.org/abs/2612.18131v1)的 epoch/取消不独立改变已有提出与提交权；[快慢控制](https://arxiv.org/abs/2612.17748v1)未显示慢计算与本地专家分置如何改变已知控制取舍。行业专用或普通传统算法不入候选。
- [Qwen Image 2.1](https://arxiv.org/html/2612.18943v1)作者仓库和 [首发日报](../../../09/21/README.md)已核北京 09-20 同族模型及采用。12-14 v1 §§3.1、4.2、5.4 补充了编解码器互换与透明锚教师的消融，只收确版证据差额，不搬日、重评或重复计入此前的缓存机制。见[周报审阅](../../2026-W51/README.md#4-证据与知识整合)。
- [ADMIT](https://arxiv.org/pdf/2612.18217v1)有[早于本窗的同题 NeurIPS 海报题录](https://neurips.cc/virtual/2026/poster/155533)与[具名 OpenReview 稿](https://openreview.net/forum?id=4sP52RCwde)。暂缺早版全文与公开钟，只认 12-14 的 arXiv 公告，不据此定原机制首公开、不用于正面结论。

## 修订恢复点

[arXiv 的 OAI 日期定义](https://info.arxiv.org/help/oa/index.html#datestamps)说明 datestamp 是元数据修改日，不能把版本提交、OAI 更新或当前页面可取单独当公告日。时间推断的 UTC 上界仍可能跨北京时间午夜。作为正控，12-18 的 OAI 含已在当时官网 replacement 原榜确认的 FastDC 和 CP-KV；反例 SP²T 的 12-14 datestamp 对应 v2 实际版本提交在 2025。现时 RSS 的日期参数不会返回旧 feed；默认 `recent` 只到 New/Cross，Wayback 历史查询未获取当日原榜。定点重开材料为含确版的同期 replacement、发行邮件或独立带时钟的同一确版完整公开原件。

| 具名确版 | 已核正文差额；尚不据此定公告日 |
| --- | --- |
| [2604.26779v2](https://arxiv.org/html/2604.26779v2) | 固定 GPU 预算的 trainer/rollout 改分配，正文有较高接受率反而慢的具体负例；235B 仍模拟，不改 Ch33 旧事实。 |
| [2611.04222v2](https://arxiv.org/html/2611.04222v2) | expert-owner 世代与终结边界，主要 benchmark 已换为匹配的 8-rank FP8/FP4 局部窗口；不回写全库或修改 Ch49 的旧版证据。 |
| [2607.29433v2](https://arxiv.org/html/2607.29433v2) | 直接偏好证据与间接推理分层，Know/Act 配对增加 oracle 与失败归因对照；不证明线上个性因果。 |
| [2607.06631v2](https://arxiv.org/html/2607.06631v2) | tri-level 改为 bi-level、联合少步蒸馏和结构剪枝；大头收益来自步数，未达端到端。 |
| [2612.08952v2](https://arxiv.org/html/2612.08952v2) | 指定 VBench 比较次数从 37/42 改为 34/42，旧实现原理并非全面变更。 |
| [2612.06903v2](https://arxiv.org/html/2612.06903v2) | 扩大改变动力学/转移对照和名义退化反证，两版本 headline 基线不能直接相减。 |
| [2609.12075v2](https://arxiv.org/html/2609.12075v2) | VLA 服务使用变化的硬件、上行假设和实验边界，旧 dual-stream/EDF 并非新机制。 |
| [2609.34045v2](https://arxiv.org/html/2609.34045v2) | 显式分配跨机 draft/verify；版本、网络与 up-front 路径有差别，不作共同吞吐保证。 |
| [2604.11810v2](https://arxiv.org/html/2604.11810v2) | 训练范围从一般训练收窄为 LoRA-SFT，并把初始样本提取、刷新和训练成本分别核。 |

另行核过 MosaicKV、GNoF、DyQ-VLA、Failure-Transparent、FlockWorld 的确版关键段和表；抽检 Teach with Blinks 只见参考编号变化，未宣称字节相同。GC-MoE K3 旧稿已有共享分支和 peer epoch，Pista v1 已有相同路径分支和局部数值，均不因版本增量再收。新稿 2612.18092 的 Unison 与另一改名家族无关。[2612.18988v2](https://arxiv.org/abs/2612.18988v2)在所核表格和限定结论没有实质差额；[2612.18627v2](https://arxiv.org/abs/2612.18627v2)有评价差额，但缺确版公告锚点，待取得后定点重开，不覆盖 v1。
