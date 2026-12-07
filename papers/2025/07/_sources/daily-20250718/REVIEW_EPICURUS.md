# 2025-07-18 Daily：两处 Books 独立写后复核

窗口为 2025-07-17 BJT。Epicurus 不是该日报作者或这两段书稿的写入者；[写前回执](INDEPENDENT_20261123_PRE.md)只用于定位，以下判断来自固定 v1 原件与实际落盘正文及两侧。只签这两处 Books POST，不签 DAY，不复核其他家族，不改 Books、日报或日期。

## Ch66 · SGV · 通过

[`PLATFORM-EVALUATION-SYSTEM` 正文](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-从被动-scorer-演进为有预算的-evidence-acquisition-policy)中“主动取证之外，也要控制”段（现 L3619，`SF-2025-ARXIV-2507-11662`）把判据产生时的可见输入与判决时的输入分开。上文限制主动取证的权限、费用与裁决效力，下文另处理 GUI 探针改变终态的问题；本段既不扩大取证权限，也不把生成判据升格为独立真值。

独立核 [SGV v1 §4.2](https://arxiv.org/html/2507.11662v1#S4.SS2) 两式：第一阶段可见任务与定义任务所需的起始状态和上下文，不读待判轨迹；第二阶段把生成判据与待判轨迹共同用于评分。[§4.3、Table 1](https://arxiv.org/html/2507.11662v1#S4.SS3) 的 VisualWebArena GPT-4.1 行，TNR 从 50% 到 65%，TPR 从 90% 到 80%；正文和案例还区分了脚本只检查部分终态与评审确实误拒两种情况。[§5 Table 3](https://arxiv.org/html/2507.11662v1#S5) 另测在线任务成功率和 token；反馈与重试不能拿离线判别改善抵账。书稿保留了两侧错误、真实任务结果和额外费用，且保留可执行检查与人审，不承诺普适收益或安全保证。无必改项。

## Ch45 · IAM · 通过

[`INFER-KV-CACHE` 正文](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#任意-chunk-复用必须先修复-position-与-conditioning-seam)中“还有一种设计不把源 K/V”段（现 L453，`SF-2025-ARXIV-2507-11953`）位于 ridge 映射加部分原生重算、按 query 选择并编译 source KV 两种状态交接之间；该段另讲替换读权重，不是交接或命中 KV。没有覆盖前后的原生计算基线。

独立核 [IAM v1 §§3.2–3.4、Eqs. (4)–(7)、Alg. 1](https://arxiv.org/html/2507.11953v1#S3)：同上下文的双模型前向建立映射，解码仅在选定目标层替换注意力权重，仍聚合目标层自己的 V；省的是被映射层的 Q/K 计算及目标 K 驻留，小模型的权重、KV、前向和注意力传递仍要计入。[§§4.1–4.4、Table 3](https://arxiv.org/html/2507.11953v1#S4) 的 8×A100 长窗实测，正文写 batch 8、表中两行写 4，且 `143.1/187.4` 与表列 `77.5%` 不符；不猜正确口径、不采用该比率。[Limitations](https://arxiv.org/html/2507.11953v1#Sx1) 明示非无损，且该实现需显式注意力分数、不能继承 FlashAttention 路径。书稿只保同请求同质量的两模型合计成本与原生回退，不授缓存等价、上线或加速承诺。无必改项。

两段各有正文 source-family 标记和固定 v1 链接；两章 `Review notes` 未见对应家族条目。本回执不充作章末注记或整日报验收。未查全文其他版本、复现附件或运行结果，未访问停查来源。
