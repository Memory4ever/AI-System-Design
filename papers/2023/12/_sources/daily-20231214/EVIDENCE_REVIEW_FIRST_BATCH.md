# 2023-12-14 Daily：独立首批证据与 Ch51 写前检查

复核者：12-06～12-09 日期隔离作者（非本日作者），2026-12-09 北京时间。只核 [日报 §3–4](../../14/README.md) 三项及 SGLang 写前差异；沿用[首批独立准入](CALIBRATION.md)已确认的本窗 BJT 12-13、实榜和 DOI，不代最终 §6、不写 Books。

- **SGLang v1 深入证据通过。** 复读 [§4、§5、§6.4.1 图 10](https://arxiv.org/html/2312.07104v1#S6.F10)：解释器对操作流及依赖负责，trace 不支持 data-dependent control flow；旧运行时只比较等待请求与已存在树，不索引等待队列。明确 fork 时，解释器先对公共前缀发一次 forward，真实 KV 入树后再发分支，不是把纯文本提示或逻辑节点当缓存；后端的同身份及驻留仍须成立。图 10 有去除解释器帮助、随机、FCFS 与最长前缀等对照，MMLU 各策略近似，而 4.4× 来自 §6.2.1 的系统间对照，不是图 10 单差额。无当前 TP、SLO 或多租户公平性结论；[v2](https://arxiv.org/html/2312.07104v2)的压缩 FSM、JSON 解码实验不得回填。
- **Ch51 写前有窄差额。** [现书原段](../../../../../books/part-05-inference-system/51-sglang.md#radixattention-的直觉)已有规范化 token prefix、cache key、已物化 KV、驱逐和最长命中策略，后面另有 GPU metadata graph 与持久后端，它们都不是 v1 的解释器提前物化。适合仅在 `INFER-SGLANG` 原前缀段补“runtime 已入树才能命中，但解释器明确 fork 时可先物化”的分工，并记无全队列索引、简单任务无明显独立收益、额外等待/驻留与局部压力；无公共前缀、容量紧或提前排队不划算时按原请求路径。此为 PRE 判定，不批准写、不替写后验收。
- **Gemini Pro API 标准证据通过，留报告。** [Google 发布页](https://blog.google/innovation-and-ai/products/gemini-api-developers-cloud/)原 `datePublished=2023-12-13T15:00:00+00:00`；[官方开发者同文](https://developers.googleblog.com/its-time-for-developers-and-enterprises-to-build-with-gemini-pro/)明确文本 Gemini Pro，图文输入/文本输出是 Pro Vision；AI Studio 和 Vertex 试用的 up to 60 requests/min 是额度，不是模型执行吞吐或生产 SLO。新接口事件不重新计 12-06 基座、不用今日功能补协议；现 [Ch62](../../../../../books/part-06-ai-infrastructure/62-gateway.md#认证授权与模型身份)已区分模型身份/访问策略，无需写历史配额。
- **千帆 flag 标准证据通过，留报告。** [官方 changelog 的 2023-12-13 项](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)只称 ERNIE 3.5/4.0 新增安全相关响应参数。我独立复取其 [3.5](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/jlil56u11)和 [4.0](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/clntwmv7t)旧链接，两者最终 HTTP 200 都是当前千帆索引而非接口原页；“200”不能支持字段类型、值、干预或默认行为。若恢复同期 schema 才重开行为，不使用本源证明安全效果。

这三项可以通过局部证据核验继续工作。其余候选、日期/修订、机构停止范围、Books 采用和必要写后均未在该回执验收。本日尚不能签完成。
