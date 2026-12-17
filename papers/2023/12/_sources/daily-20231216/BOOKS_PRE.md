# 2023-12-16 Daily：两项 Books 写前复核

- 独立复核：主对话，非日报证据作者。12-15 BJT 公告先用[当日首批校准](CALIBRATION.md)，只查两个已深审精确版本和现有书稿；此回执不签日级验收。主对话协调执行写入，实际写后须由未改书者复核。
- [PolyGRAD v1](https://arxiv.org/pdf/2312.08533v1)：§4.1–4.3、Algorithm 2 与 §5.1–5.4，Figs. 3–5/7。策略读取每轮对干净状态轨迹的估计并引导动作，状态主要由 denoiser 更新；标准化残差诊断的是集合上的动作匹配，不能认证联合 state/action 分布。固定相同动作回放的误差与 wall-clock 是不同对照；AR 在 HalfCheetah 更准，长 horizon 反侧及 Walker2d 低策略方差保持。目标 `MULTIMODAL-WORLD-MODELS` [Ch25 Imagined rollout](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout)：已有递推误差、给定动作历史、联合结果蒸馏；应补“在同一去噪过程中先要对齐生成的动作与当前策略”这条独立条件。采用一段，保留短递推与真实反馈。
- [ZeroQuant(4+2) v1](https://arxiv.org/pdf/2312.08583v1)：§4、Table 5、§5.1–5.3、Eq. 4–5、Fig. 2、App. B。E3M2 的 sign+exponent 与 mantissa 分成 4/2 位段，bias 3→15 的补偿因子 `2^12` 可折入静态 scale，处理次正规数的 exponent-zero 分支仍在，乘法仍消费 FP16 路径。等式只证明重排，不签发所有浮点算术位级等价；1.36× 是 A100-40GB/CUDA 11.8 的指定 LLaMA FFN 核相对于同 FP6 核不移位的平均对照，不是质量试验、请求吞吐或 SLO。目标 `INFER-TENSORRT-LLM` [Ch49 从表示压缩到可执行路径](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)：已有存算分开与费用清单，缺“可把常量格式转换移出逐权重热路径”的一步推导；与后章位平面 partial products 不是一件事，也不暗示 TensorRT-LLM 采用或支持该 FP6 实现。采用一段，保留同工作量回归与原生/较高精度退路。

未运行模型、kernel 或训练，未证明服务时延、全面精度保持及物理安全。由独立人核实际 Books 位置、命题、条件及相邻内容后方可记已整合。
