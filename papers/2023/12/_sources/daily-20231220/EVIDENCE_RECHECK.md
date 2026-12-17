# 2023-12-20 独立分批证据与补批校准

复核者：12-11～12-15 日期隔离作者（非本日报告作者）。来源 BJT 12-19，见 [首批校准](CALIBRATION.md)。本文件只覆盖已核的证据和二次补批，不签 §6、不改作者正文、不作写后检查。

## 本轮证据和 Books

- **PowerInfer 原稿通过；Ch54 已有覆盖。** 独立读 [IPADS 12-19 原稿 §§5.1–5.3、8](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf#page=6)：离线定常见热点放置，运行时预测活跃神经元，较冷的权重留在系统 DRAM 对应 CPU，CPU/GPU 两侧算各自活跃子集，还要传部分结果并合并；与每次搬整层或 cold 权重到 GPU 不同。13.20 tokens/s 是[第 10 页 INT4/PC-High 的组均值](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf#page=10)，OPT-175B 是该设备上约 2 tokens/s 的独立工作点；batch 变大时活跃并集削弱稀疏，长 prompt 下 CPU 路径成为代价，预测错误可能改变计算和质量。不能将上文均值、峰值、和 A100 对比填到一个模型或普适配置。当前 [Ch54 神经元放置](../../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位) 已明确说 ReLU 热权重留 GPU、冷留 CPU，各自执行子集再合并；预测漏激活改变计算以及可全驻 GPU 后收益缩小的条件也已存在。不仅有下一段的 PowerInfer-2。早版可作为日报的历史原证据，但当前差额不需要新写相同机制。
- **Cascade v1 证据通过。** [§4.1 与 §5](https://arxiv.org/html/2312.11462v1#S5)区分 Bernoulli 接受试验模拟的 EWIF 和 standardized walltime 模型；后者依据估算的不同模型相对代价，不是作者在指定设备上实测完整服务，也不是零额外验证成本的定理。只在正确的接受/拒绝校正规则下讨论目标分布，保留稿件对算法和性能证据的分离；没有相同硬件/负载端到端 delta 要写入 Ch48。

## 追加准入校准

- **R1122 PolyGRAD v1→v2：按声明收窄审修订，不新增候选。** 两份 [v1](https://arxiv.org/pdf/2312.08533v1)/[v2](https://arxiv.org/pdf/2312.08533v2)独立实取 22/23 页；第 1–2 页明确把 moderate horizon 排除 autoregressive diffusion；短程对它只保 comparable error 和作者的较低计算要求，RL 限 MuJoCo。v1 是笼统 competitive，不应反说 v1 曾明写胜出所有 AR。此为可影响引用结论的范围澄清；先比 §5 同条件曲线与附录，尚未核定新增实验，不回写上一日候选日期或按 v2 重计世界模型机制。
- **R1125 ZeroQuant 4+2：保留精度语义纠正，不扩成新质量/性能事件。** 两份 [v1](https://arxiv.org/pdf/2312.08583v1)/[v2](https://arxiv.org/pdf/2312.08583v2)均为 17 页。已定位第 7 页 v2 表 5/6 图注的 E3M2/E3M1 及删去的 FP6 CGQ 广义等同全精度段落；同页仍有较窄的接近 baseline 概述。抽核 Table 5 的前三条 CGQ 行数值一致；不可把删段当作者撤回全部结果、新量化、或实测性能降级。若 §4 拟采用精度事实，回到相同任务/模型逐项核数；表不支持泛化等同。
- **R1152 LoRAMoE 暂不重计。** [v1](https://arxiv.org/pdf/2312.09979v1)/[v2](https://arxiv.org/pdf/2312.09979v2)第 11 页的 Table 2 与后两段训练实现逐词差分未见涉及已报告表值、六专家和学习率的改动；已有旧版就写冻结主干。可把本次当标题/说明修订的代表排除；未全面比较 PDF 视觉层，如有明示的图表或结果更换再局部复开。
- **ChatGLM3 #617/#620：准入一个局部兼容修订家族，按正确性审实际范围。** 两个 [#617](https://github.com/zai-org/ChatGLM3/pull/617) / [#620](https://github.com/zai-org/ChatGLM3/pull/620) 原页实见 12-19 08:21:19Z / 09:11:45Z 合入。两个[精确 diff](https://github.com/zai-org/ChatGLM3/commit/f1852ec467b5f28f5fe1899c250f99e0f3b42733.patch)及[主 CLI 后补](https://github.com/zai-org/ChatGLM3/commit/9594024bc611f282b1dade21c09f32da3e4ee9d9.patch)支持撤掉示例自编多 GPU 映射工具，把所列入口转到 Transformers/Accelerate 的自动映射实例化；保留 `.eval()` 并不能替代之前非 CUDA 分支的显式 `.float().to(DEVICE)`。只是代码合同移交，CPU 加载 dtype 受原模型初始化、后端和依赖影响，不给回归/修复实跑结论；也不是 TP、PP 或性能发布。同事件不单独为示例文案计候选。

其余当日候选证据、触发修订、机构覆盖和必要 Books 判断仍按日报 §5 继续；本记录不授予整日通过。
