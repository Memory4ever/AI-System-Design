# 2023-04-27 首批非作者准入复核

复核者：主协调（非本日报作者）。仅准入及具名修订差额，不代 §6。

- 读实际 [04-26 05:32:00Z 公告](https://web.archive.org/web/20230426053200/https://arxiv.org/list/cs/new)，1228997 bytes，SHA-256 `732d66e09975609d823331fafc84c2c1f0576c28c534ccfcd999d8805ad762e6`，三栏同日、544 个原位完整。核以下四项完整 v1 题摘及代表排除，未把原榜当逐篇全文队列。

| 材料及原位 | 结论 / 证据最低边界 |
| --- | --- |
| [SwitchBack / StableAdamW](https://arxiv.org/abs/2304.13013v1) #280 | 通过。把 int8 linear 与低精度诊断两个命题的对照分开；实测 ViT-H 和模拟 FP8 不是一项，滞后二阶矩与尖峰的观察不直接给普遍预测。 |
| [Patch Diffusion](https://arxiv.org/abs/2304.12526v1) #81 | 通过。以随机尺度与位置条件重组训练，采样仍按原机制；核达到相似质量时的数据/迭代/整图采样支出，低数据结果不泛化为任意跨区一致性。 |
| [State Spaces Aren't Enough](https://arxiv.org/abs/2304.12776v1) #194 | 通过。S4 压缩源句状态与目标能够逐条访问源输入分开；核翻译方向、长度、加注意力和候选部署对照，反侧不能排除现代所有 SSM。 |
| [Multi-Chain Reasoning](https://arxiv.org/abs/2304.13007v1) #276 | 通过。多链中间信息参与最后生成而非只投末答案；核原调用与聚合调用、少样本、答案正确与人类正当评价分别支持什么。不当作独立 verifier。 |

- 代表排除：#277 遥感 Visual ChatGPT 是现成组件领域应用；#101 需求检索对固定 prompt 量了领域性能，没有可独立的系统增量；#100 短视频封面/标题的相关选帧依任务损失与生成目标，未披露稳健的跨任务因素。#27 PEFT-Ref 的组件统一法价值不等运行时实现和组成实证；#269 AudioGPT 的良性多轮编排没有匹配底座/工具及预算的对照。未打开任何媒体。LayerNAS 如同一题摘、同一机制、同一实证，只从博客补原件身份，不重加家族。
- [RPTQ v2](https://arxiv.org/html/2304.01089v2) → [v3](https://arxiv.org/html/2304.01089v3) #498 确加表 4/5；在 OPT-30B 的 WikiText-2 上，SmoothQuant/RPTQ 的 W4A4 PPL 为 18435.66/11.15，W4A8 为 9.96/10.22，需保反向结果和算子未证，重要修订、不重评分。
- **ICL v3 不可再以无 CoT 对照作为修订增量。** [2303.08119 v2 附录](https://arxiv.org/html/2303.08119v2)已经有 Figs.11–12 的 GSM8K/CSQA 无 CoT 两图、同目标方法，而且单示例正确/错误本来就是在给定 query 上用模型的回答定，v3 改成 positive/negative。只改变术语和体现位置，不支持旧版本从未验证的主张；没有另一个可配平的新差额则本窗排除。
- SwiftTron [v1](https://arxiv.org/html/2304.03986v1)/[v2](https://arxiv.org/html/2304.03986v2)原表的 ASIC/综合身份不变，不当硅后测量；DiffFit [v2](https://arxiv.org/html/2304.06648v2)/[v3](https://arxiv.org/html/2304.06648v3) Gamma 受限近似边界和受查证据未辨有改变。两项保不收入本次修订，未进行图像逐像素差分。
