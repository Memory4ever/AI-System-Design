# Daily Research — 2023-12-25

**规范：** V3
**窗口：** 2023-12-24 ～ 2023-12-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:37:07+08:00

## 1. 结论

三份同期实榜同为周五上一批，周日来源窗未看到新常规 CS 榜。机构侧纳入并核完 1 个家族：ChatGLM3 新增 TensorRT-LLM 引擎消费 CLI，但只证明局部构建产物接口，未证明 PP、性能或本窗首次支持。独立复核确认仅报告，未写 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 1,450 条和近窗 CDX | 已检查 | 限已验 RSS 与日期补检 |
| SRC-ANTHROPIC | 当代 Research 与近窗 CDX | 受阻 | 需要同期研究目录或具名正文 |
| SRC-GOOGLE-AI | 两官方目录与同日发现 | 受阻 | 月博客切片可查，论文历史部分未闭 |
| SRC-META-AI | 现行研究页和同期 Research 快照 | 受阻 | 快照正文未恢复日级项目列表 |
| SRC-QWEN | 历史 README 和主支日期切片 | 已检查 | 限主要项目和候选范围 |
| SRC-DEEPSEEK | LLM/DeepSeek Coder 两个主支日期切片与技术报告身份 | 已检查 | 限接收的官方范围，不代表全部历史 |
| SRC-MOONSHOT | Kimi 当前 Blog 与近窗 CDX | 受阻 | 未取得当期归档 |
| SRC-TENCENT-HUNYUAN | 按既有暂停，未访问 | 受阻 | 不用于本窗无命中判断 |
| SRC-ZAI | 当代 Research、当期主支与两份精确补丁 | 已检查 | CLI 的范围只依静态差分，Research 历史目录受限 |
| SRC-BYTEDANCE-SEED | 2023 论文及博客 US/CN 原响应 | 受阻 | US 11/12，另有语种历史缺口 |
| SRC-BAIDU-ERNIE | 博客、CDX、主支、千帆月日志 | 受阻 | 平台日志 12-24 无条，不能代替历史 Research |
| SRC-XIAOMI-MIMO | 小米官方报告确认同名项目 2025-04 首发 | 不适用 | 无 |
| SRC-MINIMAX | 现行博客与档案日期切片 | 受阻 | 同期原目录缺失 |
| SRC-ARXIV | [当日原件、发现范围和首批筛选](../_sources/daily-20231225/SCREENING.md) | 已检查 | 限常规 CS 期，非所有发布渠道 |
| SRC-TENSORRT-LLM | ChatGLM3 CLI 触发回查 v0.7.0 官方 release 与 ChatGLM 示例 | 已检查 | 已有上游支持，不采用本窗首发或性能外推 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM3 TensorRT-LLM CLI](https://github.com/zai-org/ChatGLM3/commit/55b3a89f2c1a5bbdf3132b50bc134c249ca49431) | 2023-12-24 | 新增消费既有引擎的本地交互入口；总 rank 验证不等于 TP/PP 布局匹配；2 + 1 + 1 = 4 | 深入完成 | 仅报告：确版接口反侧，不改变 Books 结论 |

## 4. 证据与知识整合

### [ChatGLM3 TensorRT-LLM CLI](https://github.com/zai-org/ChatGLM3/commit/55b3a89f2c1a5bbdf3132b50bc134c249ca49431)

主支 [55b3a89](https://github.com/zai-org/ChatGLM3/commit/55b3a89f2c1a5bbdf3132b50bc134c249ca49431) 于 BJT 22:54:22 加入 CLI；[503111f](https://github.com/zai-org/ChatGLM3/commit/503111f6ac70425c216eebdb5cf4a02b0add769e) 于 22:57:22 改目录拼写和 README 链接，脚本内容未变。一个家族，不把重命名算升级。

- [该版 CLI](https://github.com/zai-org/ChatGLM3/blob/503111f6ac70425c216eebdb5cf4a02b0add769e/tensorrt_llm_demo/tensorrt_llm_cli_demo.py#L103-L157) 从构建 `config.json` 读取精度、attention plugin、并行度和 quant mode，输出配额受 build 与 CLI 两者中的较小值约束；tokenizer 需另行匹配。选择 rank 对应序列化产物传入 `GenerationSession`，不是新增 builder、内核或服务调度器。
- 同一段虽断言 MPI rank 总数等于 `TP × PP`，却把该总数用在文件名匹配以及 `Mapping(..., tp_size=world_size)`，未传 PP；head、KV head、hidden 划分仍用原 TP。[v0.7.0 的 Mapping](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.0/tensorrt_llm/mapping.py) 默认 PP=1。PP=1 时两种 TP 算法才不会因此不同，但不证明其他参数已经匹配或运行一定成功；PP>1 的静态映射不能由 rank 数断言批准。未进行 GPU 引擎运行，没有吞吐、时延、质量或部署兼容数据。
- [TensorRT-LLM v0.7.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0) 与其[固定版本 ChatGLM README](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.0/examples/chatglm/README.md) 已在本窗前提供 ChatGLM3、Base、32K 的上游构建/运行说明，支持表 TP=Y、PP 留白。此处只计下游本地消费接口；[PowerInfer 当日演示](https://github.com/Tiiny-AI/PowerInfer#news)未新增可核调度或对照，也不重复计其旧正文。

**Books：仅报告。** [INFER-TENSORRT-LLM / Ch49 的 Build-time 与 Runtime-time](../../../../books/part-05-inference-system/49-tensorrt-llm.md#build-time-与-runtime-time) 已明确 tokenizer、量化语义、硬件、版本和并行布局由 build/runtime 双方共同约束，并需多 rank 正确性验证。旧版单 CLI 举例，不改变这些设计条件，不另写 Books。

## 5. 缺口与下一步

本窗终态保留项，不支持正面证据、Books 或无遗漏断言；定点重开条件如下：

- [Anthropic](https://www.anthropic.com/research)、[DeepMind/Google 论文目录](https://deepmind.google/research/publications/)、[Meta Research](https://ai.meta.com/research/)、[Kimi](https://platform.kimi.com/blog)、[MiniMax](https://www.minimax.io/blog)：现行目录和逐源历史/日期补查未恢复当期研究切片（Meta 实际近窗快照可见 Research 标题但没有可读日期列表）。取得可覆盖窗口的同期官方索引或带日级时间的具名正文，只重开相关 §2 来源。
- [Seed](../_sources/daily-20231225/raw/seed-2023-type-1-US.json)：US 11/12 差额及无明细的 CN/博客需真实缺失对象、同期目录或有日期的原始发布。只重开此分支，不将旁期返回当零项。
- [ERNIE 研究目录](https://ernie.baidu.com/blog/zh/)仍缺；[ERNIE develop 日切](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-12-23&until=2023-12-25)实见无提交，千帆逐日档本窗无条。只有可日期定位的历史研究目录或具名原件才能补研究支路，两个已核范围不代替它。
- 混元按授权维持暂停；只有收到恢复授权才重新打开对应行，不做旁路扫描。

## 6. 复核

复核者：主对话复核（非本日报作者）
结论：通过

独立回读唯一候选的主支差分、实际 CLI、上游映射与 Ch49；对日榜、窗口内外和历史档案抽验，吸收[首批校准](../_sources/daily-20231225/CALIBRATION.md)后扩大核了实际代码与来源停止范围，不把缺档冒充覆盖。见[独立验收记录](../_sources/daily-20231225/REVIEW.md)。
