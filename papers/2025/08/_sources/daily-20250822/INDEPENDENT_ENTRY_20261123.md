# 08-22 · 独立首批准入

主会话，非日报作者。只核 2025-08-21 BJT 的[具名提议](CALIBRATION.md)。独立解析实取[官方 CS 公告正文](https://web.archive.org/web/20250821120705id_/https://arxiv.org/list/cs/new)，页签 Thursday, 21 August 2025；2,126,102 bytes、SHA-256 `b934ed2ec885ea88237a6686940d3d757320841ce1f0d418d7bac639dc43e22a`，405 New、43 Cross、256 Replacement，704 个唯一 ID。本回执只读八个具名榜上完整题摘和适用官方原文，不把公告总数当读证量。仅定点相邻家族去重，不用 Catchup 或混元。

## 六项原榜

| 原件 | 判定与最小必要域 |
| --- | --- |
| #41 [DLLMQuant](https://arxiv.org/html/2508.14090v1) | **通过 6。** 将训练外校准由静态样本扩为去噪时间与 mask 状态，另把互动信号、激活位宽和权重误差补偿分开。核三开关反侧和同采样质量，不能以模拟量化或低位宽直接证明实际 kernel。 |
| #45 [Hard Examples for GRPO](https://arxiv.org/html/2508.14094v1) | **通过 6。** 同问题来源和标注上限下，难度筛选可能改变可用的同题差分样本，适用范围并非越难越好。核基座估难、等采样/标注预算的区别、准确率分母，以及全组失败的反侧。 |
| #79 [DPad](https://arxiv.org/html/2508.14148v1) | **通过 6。** 有界未定区域控制扩散 attention 计算，和已确认 prefix、整个预算与精确 AR 的语义分开。大倍率须限定 vanilla、输出上限与缓存等，不能直接用于混合 runtime。 |
| #201 [Disentanglement in T-space](https://arxiv.org/html/2508.14413v1) | **通过 6。** 少噪声状态的 schedule 与把各时段拆成可独立拟合的模型是两个干预。核从独立训练到可组合采样的实际连接、模型规模、总训练费用/墙钟和质量，局部时段的收敛不能代表全链。 |
| #332 [MCP-Universe](https://arxiv.org/html/2508.14704v1) | **通过 6，只取良性评价。** 格式、静态答案、动态外部真值是不同消费者；只核无副作用的 benchmark 协议、可复验性、模型/工具/时效条件，不取实际操作、攻击或自动化流程。[Salesforce Blog](https://www.salesforce.com/blog/mcp-universe/)属于 08-22 的已知后邻，不挪本日原榜或把博客计第二个家族。 |
| #405 [Quantization Meets dLLMs](https://arxiv.org/html/2508.14896v1#S3) | **通过 5。** 只收已有 PTQ 横向对照和异常激活分布的观察，与 #41 的算法改动分开。需给相同模型/位宽的失败、精度和任务反侧；避免拿未发布制品或未来计划证明运行。 |

代表排除 #18 [访谈](https://arxiv.org/abs/2508.14066v1)的 13 人访谈能说受访方评估实践，不产生可移植机制或上线默认选择；#135 [形态分词](https://arxiv.org/abs/2508.14292v1)有实际词法-BPE 接口和组成指标，但当前题摘不支持下游质量、上下文预算或 TTFT 的独立判断，仅在可核控制对照出现时点开。排除理由不按题名/领域一律套用。

## 机构事件的差额

- **DeepSeek V3.1 通过 6，正式 API 交付。** [08-21 官方公告](https://api-docs.deepseek.com/news/news250821/)将一个家族以 Think/Non-Think 和模板约束交付；不能把两 API 别名当两次训练，Base 的较早可见性按对应单日处理。核模式、模板和质量方法，不称内部控制器训练已证。
- **Seed-OSS 官博同家族，暂不作为独立候选。** [08-21 官网正文](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)的三制品、512K 及预算控制在作者[发布 README/模型卡](https://github.com/ByteDance-Seed/seed-oss)已有同核说明。08-20 官方开放声明与 08-21 官网技术页是不同日期角色。只作来源确认；若实际找到官网独有的可支撑机制或新对照才定点报差额，不能重计开放权重或按作者博客时间改旧候选。
- **Responses connectors 通过 5，具名托管接口。** [2025-08-21 Changelog](https://developers.openai.com/api/docs/changelog)实列厂商维护包装，和 08-20 Conversations、一般 remote MCP、ChatGPT 的产品入口分开。只核允许的读取范围、授权保留和外部工具所有权，不能把当前支持集、运行策略或协议新发明倒填 2025。
- **端侧生成披露通过 5，限定工程分工。** [Google Research 08-21 原文](https://research.google/blog/from-massive-models-to-mobile-magic-the-tech-behind-youtube-real-time-generative-ai-effects/)支持单任务 teacher–student 与端侧每帧处理阶段的取舍。只核非身份的任务范围、设备、帧处理/费用与受测边界，不把示范用户数、效果数或页面发布日期当同质量实时能力或新产品首发。不取身份和实际仿冒流程。

以上九项可进入原合同必要审阅，Seed 同机制不重复列。没有放行整日、Books 或实际写入。
