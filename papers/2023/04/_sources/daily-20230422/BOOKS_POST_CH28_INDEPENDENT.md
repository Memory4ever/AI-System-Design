# 2023-04-22：Ch28 独立写后复核

复核者：主协调，非书稿写入者。结论：Ch28 实际写入通过；不代整日验收。

读回 [TRAIN-PRETRAINING 逐层学习率诊断](../../../../../books/part-04-training-system/28-pretraining.md#哪些情况下值得引入-m_ls)及下面 controller 新状态小节。原先同一 checkpoint 的受控 epsilon 干预仍在；新的 [Adam exact v1](https://arxiv.org/html/2304.09871v1#S6)段明确只从同一组 moments 做实际更新／去 epsilon 诊断读数对照，分母非零条件保留，不默认改变训练。65B/546B 的阶段分布、546B 两个尖峰图与假说在正文未被写成因果或适用所有规模的阈值。先观测、再决定是否受控干预，自然交接到下一节 controller state。对应源家族仅一处，与 [PRE](BOOKS_PRE_INDEPENDENT.md)一致；没有覆盖本章先前 BloombergGPT 写入。
