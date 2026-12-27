# 2023-06-28：生成与执行后批独立核验

复核者：主协调者（非报告作者）。只核实际证据切片与拟准入，不代日级签。

- **#32 DDM**：[v1 Table 1](https://arxiv.org/pdf/2306.13720v1#page=7) 核无条件 CIFAR-10、10 NFE 13.92/27.64 与 1000 NFE 2.40/2.19 的排序翻转；不可当作同底模逐处对照或时延。准入。
- **#45 ZestGuide**：[v1 pp.5–9](https://arxiv.org/pdf/2306.13754v1#page=6) 2.2B LDM 的同模型引导与 SD 横向列不能混；Table 2 和强度消融确知提高部分 mIoU 并可降 FID 表现，额外逐程梯度且小目标可能忽略。不用未训练 layout 分支证明生成免费。准入。
- **#349 Decompose/Realign**：[v1 Table 1](https://arxiv.org/pdf/2306.14408v1#page=7) 深度档 0.6971/91.54 是 **SD+ControlNet** 行，不是 T2I-Adapter 行，0.7554/93.24 为作者方法。这是文本相似度上升同时条件距离变差；请修发现账和正文基线，不融合两个消费者。对齐需用户配对和额外分支。准入。
- **#403 A-STAR**：[v1 Table 2](https://arxiv.org/pdf/2306.14544v1#page=8) 四行 animal-object .78/.83/.82/.84（无、保留、分离、两者），明确为 BLIP 生成 caption 与原提示的代理，不是完全正确属性建模。迭代梯度和全提示分布未省。准入。
- **#440 CAC**：[v1 p.7](https://arxiv.org/pdf/2306.14636v1#page=7) 同 SD 2.1 的 mAP50 .0588→.1650、KID .00733→.00786，9.20→9.28 秒只是该 V100/50 步工作点；不把前向调制写成零开销或所有画质提升。准入。
- **#412 U-TOE**：[v1 Table V](https://arxiv.org/pdf/2306.14574v1#page=6) 46.682 µs 与 80.23% 是第二 fused op 和算子总时人口；整个程序的时钟、静态 ELF 资源和板卡比较分开，不以权重名称证明归因。准入。
- **#180 H2O**：[v1 Table 4 p.9](https://arxiv.org/pdf/2306.14048v1#page=9) 中 48/84/85 的确见于 **OPT-30B 5-shot、20% cache budget 的 Table 4**（local/H2O/full），不是 Table 1，也不是等预算比较 full；限 local 和 H2O 同预算，full 作不同容量参照。早公开仓已含任务和比较脚本，论文可补量化对照，不重收算法或吞吐。只在作者确认该表对照确为可采新增的前提下采用。
