# 2023-02-22 Daily：首批独立准入与日期核查

复核者：总协调（非本日报作者）。范围为 [作者首批](DISCOVERY.md#首批拟纳入与代表样本)的六条拟入选、两个相关边界和两个明确排除，不是最终排序、证据深读或整日复核。

- **公告覆盖边界。** 重新用 Availability 在 UTC 02-21 01:10、10:00、15:59 定位，三次均指向 [20230220213801 的实际原榜](https://web.archive.org/web/20230220213801/https://arxiv.org/list/cs/new)。原榜页内明确是 Thu16→Fri17 收件的 Mon 20 Feb 旧批，New/Cross/Replace 从 #1/#212/#261，止 #445；这十个 ID 在原榜均未出现，新稿末 ID 为 2302.09057。回放捕获落北京 02-21 不等页面公告日。按附时区官方日程，该批早于目标 02-21 北京日；报道需保留该日全榜缺口，不能用旧榜或 v1 登记替 Cross/Replace。
- **六条准入通过，逐项同窗联合定日。** 原 [DataCite 四页](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-20T16%3A00%3A00Z+TO+2023-02-21T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)直接核 exact DOI，六条均为 arxiv.content、findable、唯一 v1 提交与精确摘要版相符，UTC 名义最早界 02-21 01:00、登记晚界 02:08:21–02:34:12，同北京日。未用 2302.09108 后改的 `Updated` 字段作首发：
  - [ViTA v1](https://arxiv.org/abs/2302.09108v1) 面向受限端侧资源的 head-level 流水和跨层 MLP 留存是采点，不是「Transformer 在任何硬件 90%」；后续比较真实与综合证据。
  - [KILM v1](https://arxiv.org/abs/2302.09170v1) 具体改变继续预训练的预测目标，不增加架构参数；要区分局部可提取与事实验证，已有 Amazon 目录只作定点去重。
  - [Prompt Constraints v1](https://arxiv.org/abs/2302.09185v1) 单条件受限测试可定位结构/风格不遵从，普通文本质量机制，绑定作者被测端点和外部 judge；不读或采用攻击用途。
  - [Scalable Prompt Generation v1](https://arxiv.org/abs/2302.09236v1) 训练中按示例/连续 prompt 长度产生多个可学习提示，配 prototype verbalizer 消除人工 readout，不等在线拼模板。比较域和 SSL 标注比例后决定唯一 owner。
  - [Infinite-Dimensional Diffusion v1](https://arxiv.org/abs/2302.10130v1) 先定义函数空间扩散再离散，以正则性、离散及条件推断约束决定何种分辨率可转移。不能以新版结论补 v1 或用摘要签任意空间 dimension-free。
  - [Cross-domain Compositing v1](https://arxiv.org/abs/2302.10167v1) 已有模型上的局部条件迭代引入生成/保持边界及多次计算；须核同设置和形变代价，而非再收一般附加条件的图像应用。
- **UTP 暂留精确日期缺口。** [v1](https://arxiv.org/abs/2302.09302v1)的可读题摘确有表/文本/联合输入约束，不能按无贡献关闭。但 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2302.09302)最早可能时点 02-17 01:00Z、登记 02-21 02:13:05Z，跨北京日；v1 Updated 不是公告，现已取到的 02-20 旧榜无该号，也不给纯排除法上的全部批次。需要 02-21 原作者准确发布或带同版题目的原榜，再入 §3。
- **MAIE 不作为首发，作为同家族重要扩展拟入。** 正确的前稿是 [AAMAS 2022 年三页原文](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p1684.pdf)而非 2023；作者前稿已有 alignment、importance、同一 Mining 和速度叙述。其 [arXiv 同家族 2023 扩展原稿](https://arxiv.org/html/2302.09318v1#S5.SS4)有 02-18 12:35:42Z 提交与 02-21 02:13:29Z exact DOI 登记，同前六项方式缩到北京 02-21；新增普通 Audio-Visual Navigation 的去 alignment、去 importance、两者都去控制（§V-D/Fig. 9），这改变的是对组件必要性的证据，不是旧图像配合音频机制的首次提出。仅复核普通仿真、可限制到该对照；同作者版本事件不重复家族评分。
- 代表排除：阅读 [Vega/GLUE](https://arxiv.org/abs/2302.09268v1)原题摘，主结果明归 2022-01，当前未形成新机制，定点核配方消融若有新的有界决定再裁；[基础模型综述](https://arxiv.org/abs/2302.09419v1)主线相关但没有新增受测机制，非暂停或缺日期，故按贡献排除。
