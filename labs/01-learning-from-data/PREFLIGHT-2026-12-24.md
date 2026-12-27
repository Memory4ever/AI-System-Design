# Lab 01 前置实验合同（W01）

- 日期：2026-12-24
- 来源：W01 Lab 01 原 W2 前置，承接 [Lab 00 验收](../00-experiment-contract/cpu-baseline/ACCEPTANCE-2026-12-16.md)。
- 状态：实验设计及手算参考已准备，未执行正式 PyTorch 验收（E0）。不使用生产 GPU 或实际 PII 数据。

## 1. 可复现的合成数据与切分

固定 seed=42。此手算 fixture 是明确列出的常量，不依赖随机生成；后续扩展生成器使用显式 seed，并保留生成器版本和最终数据。固定 train、validation、test 的实际 ID，而非仅记录比例或者 seed。

梯度单步 fixture（x 为标量，y 为 0/1）：

| ID | x | y | Split |
| --- | --- | --- | --- |
| A | 1 | 0 | Train |
| B | 2 | 1 | Train |
| C | 2 | 0 | Validation |
| D | 1 | 1 | Validation |
| E | 3 | 0 | Test |
| F | 3 | 1 | Test |

固定训练 batch=[A,B]，batch_size=2，不 shuffle。故意设计的相同特征值以及冲突标签只用于梯度核验，不用于估计真实业务泛化。

独立泛化 fixture：每个 split 8 条、标签 y∈{-1,+1} 各 4 条；每种标签对应 3 条 x=y、1 条 x=-y。Train、Validation 中 s=y，Test 中 s=-y。固定 ID 为 train-01…08、val-01…08、test-01…08；每个 split 先 y=+1 四条再 y=-1 四条，每组最后一条翻转 x。此受控合成分布允许特征值组合重复，但 ID 不交叉；不能当作自然数据上的独立样本泛化证据。另构造逐条配对反事实，只翻转 s，不改 x、y，记录预测是否改变。真实数据需另外验证模板/来源/近重复泄漏。

## 2. 单步梯度 correctness oracle

统一模型 z=w*x，无 bias；初始 w=0，fresh SGD，lr=0.4，momentum=0，weight_decay=0；CPU float64；BCEWithLogitsLoss，reduction=mean，清空旧梯度。

- Forward: z=[0,0]，p=sigmoid(z)=[0.5,0.5]，L=ln(2)≈0.69314718056。
- Backward: dL/dw = mean((p−y)*x) = (0.5*1 + (0.5−1)*2)/2 = −0.25。
- Step: w_new=0−0.4*(−0.25)=0.1。
- 新一次 forward: mean(softplus(0.1), softplus(−0.2))≈0.67126776473。
- 对照条件：相同初始值与 batch，仅改变实现方式（手算 reference vs autograd）；梯度、权重、loss 按 abs_tol=1e−10、rel_tol=1e−10 比较。
- 故障注入：reduction=sum 会得到梯度 −0.5，w=0.2；用同一 mean objective 复评仍会看到 loss 约 0.655577，甚至更低，却不符合正确的 mean 梯度。这证明 loss 下降不是正确性的充分条件。

## 3. 记录与验收

- 输入条件：代码 revision、Python/PyTorch 版本、device/dtype、seed、数据 generator/manifest 与 split ID、实际 batch 顺序、初始权重、loss 及 reduction、optimizer state 与超参数。
- 输出指标：旧权重的 loss、backward 后 step 前梯度、step 后权重与新 forward loss；后续泛化实验另报各 split accuracy、precision、recall、混淆与分布切片。
- 本人通过逐步讨论提出困难负样本、去掉提示的正样本、记录梯度和更新权重、固定 split、lr、初始权重、seed/batch size；补充实际样本 ID 与顺序，避免同 seed 但输入顺序变化。
- W01 前置项只验收设计；W02 按 README 运行真实 autograd、训练及泛化对照并保存原始结果、checkpoint。不得仅凭口述勾选 Lab01 正式验收。
