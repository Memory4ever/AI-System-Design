# 2025-07-18 Daily：两处 Books 差额独立写前复核

主会话非日报作者。只复用[当日首批校准](CALIBRATION.md)与 [07-17 BJT 证据](REVIEWS.md)，不改日期、不重扫公告。下列是拟采用命题的局部深入复核，不签其他候选、共享书稿写后或整日。

- [SGV v1](https://arxiv.org/html/2507.11662v1#S4.SS2) §4.2 两个条件概率式、§4.3/Tables 1–2、§5/T3：第一阶段看任务以及为明确目标必需的起始观察，而不看待判完整轨迹；第二阶段再评价轨迹。Table 1 中 GPT-4.1 的 TNR 50→65，但 TPR 90→80，不能写成准确性双边同升。参照部分环境脚本，脚本存在只检查部分终态的限制；§5 的在线干预、反馈重试与额外 token 要另封账。Ch66 [主动取证](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-从被动-scorer-演进为有预算的-evidence-acquisition-policy)实际相邻有证据采集、判决及已有环境安全界限；补的是**待判轨迹是否进入判据生成的可见域**，不是换一个独立权威、宣称已定位内部原因或拓宽可操作权限。
- [IAM v1](https://arxiv.org/html/2507.11953v1#S3) §§3.2–3.4/Eqs. (4)–(7)/Alg. 1、§4.1–4.4/T3 与 Limitations：配对校准只把小模型 attention weights 给目标指定层；目标 V/后续仍计算，源模型有权重和自身 KV；局部替换使目标该层可省 Q/K 和 K cache，但不是相同权重的 KV hit，也不是把源 K/V 全量映射成目标状态。8×A100 的长窗正文 batch=8、Table 3 表格 batch=4，长窗 KV 143.1/187.4 与表内 77.5% 不一致；型号/层/质量、额外运行和访存需一起测，不迁移其生产加速。Ch45 [跨模型复用](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)当前实际讲 ridge/稀疏 KV 转换与部分重算；补的是**近似的是读权重而不是替换/命中状态**，同上下文核两模型实际驻留和质量，失配保目标原生计算。
