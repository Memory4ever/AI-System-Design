# 2023-10-05 Daily：两项实稿与四个排除的独立回执

## 两项实稿

Boyle，非以下两项实际稿作者。复用此前已经实读 [日报 §§3–4](../../05/README.md#4-证据与知识整合)、两份确版和原始日期字段的独立结果。两项均通过，维持「仅报告」。[同期 Issue #24](https://github.com/qiaoyuet/arxiv_daily/issues/24#issue-1926666751)列明对应题名与 ID；其创建时间不是公告。官方 v1 履历的提交为 10-03 13:05:36Z／01:26:39Z，在同一纽约截线内；相对 10-04 00:00Z 名义最早公告，[DeepZero](https://api.datacite.org/dois/10.48550/arXiv.2310.02025)／[LLMAO](https://api.datacite.org/dois/10.48550/arXiv.2310.01726) 的 `arxiv.content / findable` 登记上界 01:32:15Z／01:25:09Z，分别限在北京时间 10-04，不等全球首发。

- [DeepZero v1 §§3.1、4–6.1、Fig. 6/Table 1](https://arxiv.org/pdf/2310.02025v1#page=8)：ResNet-20/CIFAR-10 的 90%–99% 档高于对应的一阶权重稀疏组，仍低于稠密一阶参考。同宽 64 的 Align-ada→DeepZero 是 49.9%→64.1% 和 0.48→28.15 小时，不是同算子权限或等成本。特征重用消费中间特征，不授只有输出的黑盒同速；不外推 LLM 或其它应用，不改 Ch28。
- [LLMAO v1 §§3–4/Table 2](https://arxiv.org/pdf/2310.01726v1#page=8)：只取 Defects4J 1.2.0 的 395 个普通缺陷，CodeGen-16B 对 TRANSFER-FL 的 Top-1 为 88/86、Top-5 为 183/160。给定文件后的前 N 行命中标注是优先核查信号，不证明找对文件、实际修复或替代测试；输入、训练预算和并列口径不同，不作安全或部署推论。

## 四条代表排除

复读 [DISCOVERY 的机构首批四个样本](DISCOVERY.md#机构首批样本)所指官方原件，四条排除维持。只校准这四个机构样本，不把它们替代 arXiv 日期隔离或扩大为来源覆盖。

- [W&B Cookbook，10-04](https://developers.openai.com/cookbook/examples/third_party/gpt_finetuning_with_wandb)：微调运行、模型和数据同步到仪表板；不改变训练目标、检查点语义或结果等价。现行归档标记不是排除的唯一依据。
- [OpenAI 状态通告](https://status.openai.com/incidents/01JMYB67AKAF2PYHR1EFARNZ7D)：实际只有调查、监控和恢复更新，即使明确受影响的是依赖 GPT-4 的 ChatGPT 服务，也未披露根因或可转用的技术更改。非研究候选，不以显示时间推来源覆盖。
- [Assistant with Bard，10-04](https://blog.google/products-and-platforms/products/assistant/google-assistant-bard-generative-ai/)：早期产品演示和分阶段测试计划，不披露跨应用权限合同、动作验证或可比技术评测；未来支持不作当天上线或机制证据。
- [Google Research 球面 CNN，10-04](https://research.google/blog/scalable-spherical-cnns-for-scientific-applications/)：文章确有旋转等变和分布式训练的科学计算技术，并指向此前 ICML 2023；采用场景不直接建立本项目基础模型训练/执行增量。不把范围排除写成没有技术贡献。

仅上述局部通过，未复核其余候选、Books 或整日。
