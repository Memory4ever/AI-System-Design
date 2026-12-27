# 2023-03-14 Daily：Alpaca 工件准入及证据独立核查

复核者：总协调（非 03-14 报告作者；仅核此工件事件，不是整日复核）。

- 日期与版次：[Stanford 原发](https://crfm.stanford.edu/2023/03/13/alpaca.html)落款 03-13；作者给出的[窗内回放](https://web.archive.org/web/20230313150221id_/https://crfm.stanford.edu/2023/03/13/alpaca.html)以原文可见作为窗口证据，不是首发分钟。复核直接读取[首发提交定版 README](https://raw.githubusercontent.com/tatsu-lab/stanford_alpaca/f13496211289def0ff88ae673389ae14a818b4b3/README.md)的 Initial release、Data Release、Data Generation Process、Fine-tuning；不拿现在主支已经有微调脚本的状态替代首发。
- 准入通过：与 [Self-Instruct v1](https://arxiv.org/abs/2212.10560v1) 的数据自举方法区分；事件是预训练 7B 学生经小种子、单例合成示范得到可复查 SFT 数据及参数配方（不是新优化目标）。52K 数据、数据生成说明/代码、训练配方是此次明确放出的边界；原发布只计划未来释放模型权重，定版 README 也明确稳定微调代码尚未释放，不能称已交付权重、完整训练工具或商用模型。
- 机制与代价：作者原文给出的人工种子 175 条；定版 README 的每次 20 指令、每指令保 1 实例及去掉分类/非分类分路，同时更换教师、提示和采样配方。控制的是每 API 调用的产量与每任务曝光，不支持把总费用下降验给任何单变量。检查条件为 LLaMA 7B、作者称 8 张 A100 80GB（3h）、标准监督、单轮任务；教师 API、失败与样本审校、学生训练、能力/安全回归及授权分别计量，不能换算通用复现预算。
- 证据与限制：作者 5 人在 Self-Instruct 评估套题盲评，给出单轮 90 对 89 的胜数；未支持同预算独立因果、统计等价、OOD、生产质量或安全。作者页当前明确撤下互动 Demo，理由包括托管费与过滤缺陷；不能将当前可访问数据、权重或许可外推为上线授权。
- Books 比较：Ch29 `TRAIN-SFT` 已有 [示范输入与 response 目标的分离](../../../../../books/part-04-training-system/29-sft.md#demonstration-数据定义了什么)、[SFT 数据质量](../../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)及[硬蒸馏分界](../../../../../books/part-04-training-system/29-sft.md#distillation先定义目标与-prefix再比较-teacher)。此稿缺消融，不证明按 20 指令批发或取单实例本身改善规模/泛化；宜保留其公开工件与小基座配方为仅报告的历史证据，不再把已有机制改写成品牌段落。如果作者主张更窄的新品（如工件合同/差异），先另给明确 owner 与新证据提交复核。
