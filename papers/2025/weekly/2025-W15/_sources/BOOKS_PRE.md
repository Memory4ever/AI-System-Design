# W15 Books 写前提案：TRAIN-DATA Ch27

**状态：** 2026-12-08 主线独立 PRE 通过并授权本作者独占写一段及一条 note。已按原文实际保存；作者回读 [Ch27 正文锚点](../../../../../books/part-04-training-system/27-data.md#provenance-必须追踪到派生记录与-token而不只停在数据集版本) 和 [Review notes](../../../../../books/part-04-training-system/27-data.md#review-notes)，逐字比对通过、两个位置无误；当次正文 L1847、note L2193。只插入 4 行（含空行），无删除与 marker 移动；无受限摘录示例。来源/owner 独立核验与授权已过，**非写入者实际 POST 未记录**。

**唯一 owner 与窄位：** `TRAIN-DATA` [Ch27「Provenance 必须追踪到派生记录与 token，而不只停在数据集版本」](../../../../../books/part-04-training-system/27-data.md#provenance-必须追踪到派生记录与-token而不只停在数据集版本)。保留本节既有正文及 `semantic-body-binding:SF-2026-ARXIV-2606-12385`，在该 marker 后、下一标题「Data Attribution 本身也需要对抗性 Provenance Contract」前放一段；不改变相邻 audit 或后续反事实影响段落。现文已有保留/索引成员关系、评测集→训练集污染检查、record→训练步/checkpoint 谱系、以及行为归因。缺的是反向的 **生成 span→声明语料原文** 观测及其阴性边界，不能混用前三种证据。

**逐字正文：**

> 已经生成的回答还可以反过来查声明语料：固定模型版本、各训练阶段的索引范围和 tokenizer，用输出中的连续 token span 查到可复核的文档与位置。[OLMoTrace 的受限案例](https://arxiv.org/html/2504.07096v1#S3)先找逐字匹配的最大自足片段，再按稀有度剪枝、限制每个片段的展示文档数并重排。命中只证明这段文字出现在指定索引，不证明该样本在哪一步被消费、使模型产生了这个回答，或可为答案事实背书；未展示也可能是覆盖、剪枝或采样所致。语料与索引不能绑定、摘录未获授权或不能安全披露时，只记录未知，不公开原文；样本消费仍看训练谱系，行为归因仍需独立干预或反事实对照。索引构建、版本维护、查询 I/O 和摘录审核都应计入审计成本。

**逐字 review note（现有 Review Notes 段，两者同写）：**

> - `SF-2025-ARXIV-2504-07096` — W15 OLMoTrace exact v1 §§2–4、附录 B/C 与 Limitations。这里只增加输出 span 对声明索引的逐字成员证据，保留训练谱系、因果干预和摘录资格独立；无服务复现、完整召回或事实性结论。

[原证据、分母与成本](EVIDENCE.md#ai2-olmotrace)。不另提章节；具体 release/patch 的版本边界见 [周报](../README.md#4-证据与知识整合)。
