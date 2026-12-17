# 2023-12-13 Daily：四项 Replace 独立校准

非作者：Goodall。仅核 BJT 2023-12-12 来源窗内四项；未签 §6。独立解析[右缘真实 arXiv 榜](https://web.archive.org/web/20231212155155id_/https://arxiv.org/list/cs/new)，R1010/R1022/R1084/R1115 与以下父子对逐条一致。不用 PDF 页首的投稿时钟；未复做 R986、未接手 R1125。

## R1010 L2MAC：新评估成立，补测试适配边界

- [v1](https://arxiv.org/html/2310.02003v1) 已有持久文件、长任务机制与主要实验；相对该版，[v2 附录 L/T7](https://arxiv.org/html/2310.02003v2#A12) 的 URL shortener 人写测试及五 seed 对照确为新增。T7 在生成上下文不提供人写用例；作者随后**用 GPT-4 将这些用例适配到各生成代码库**。HT% 不是原封未动的外部执行 oracle，更不是独立认证或规避测试的证明。
- 同一 Code-L2MAC 行：Features% `89.4±12`、HT% `71.1±50.3`、自生成单元测试行覆盖 `77.2±53.7`；原表把 ± 定义为 95% CI，不是 std。一个任务、五 seed、区间很宽，三列分母不同；不能把它们相减当作单一方案造成的下降，也不能认定不展示用例导致相对 T6 的改善。仅报此验收差额，Ch81 的代理/实际验收原则不需重写。

## R1022 Geometry of Truth：旧模板反例不作新增，保新诊断

- [v1 §2](https://arxiv.org/html/2310.06824v1#S2) 的 T1 已列 `companies_true_false`、`common_claim_true_false`、`counterfact_true_false`，包括 1,200/4,450/31,960 三个规模。更关键的是，**v1 [Appendix D/Fig.9](https://arxiv.org/html/2310.06824v1#A4) 已明确说公司的三个聚类对应三个陈述模板**；v2 [Appendix E/Fig.13](https://arxiv.org/html/2310.06824v2#A5) 复述它，不把这项当作新反例。主 LLaMA-13B 读出层从 v1 §3 的 12 改为 v2 §3/§4.2 的 13，此处不是仅换图而保持条件不变。
- 可收窄到 [v2 §5.1/Fig.6](https://arxiv.org/html/2310.06824v2#S5.SS1) 新增的隐藏状态相关性分区诊断，以及 [附录 J](https://arxiv.org/html/2310.06824v2#A10) 新列的敏感性/归一化边界：响应量来自 TRUE/FALSE 两个标签词的输出概率差，不是开放回答的外部真值；仅在指定模型、数据和模板里可用。v1 已有干预比较，不重计这个方向本身；不给操作细节、不能从标签输出变动推出通用事实理解或已证成推理链。仅报告此测量新增，Ch5 已有边界。

## R1084 TaskBench：同正文，不重计

[v1](https://arxiv.org/html/2311.18760v1)/[v2](https://arxiv.org/html/2311.18760v2) 实取，经 DOM 独立提取 article 的标题、段落、图注和表单元，折叠空白后各 2,565 块，顺序相同，序列 SHA-256 同为 `faa6f5cc551e53f36a2f707b9a62f1fbe1880b85e0ada5f326bab012b648b1e4`。仅证明该正文投影一致，不声明 PDF/图像字节相同；不重计既有报告，也不用后来版本。

## R1115 Holmes：v2→v3 条件与表不改，不重计

[v2](https://arxiv.org/html/2312.03549v2)/[v3](https://arxiv.org/html/2312.03549v3) 实取，Fig.7/8/9 图注与 T5 完整文本逐项一致。Fig.8 与同条件 T5 是参数组 3、8 节点（4 RoCE、4 IB）；Fig.9 另为参数组 7/8 的节点数变化。§3–4 条件重排不改变这些实验身份，不能当新网络机制、吞吐反转或新工件；未检所有图像字节。仅这一对版代表排除，不替代较早版本的差额。
