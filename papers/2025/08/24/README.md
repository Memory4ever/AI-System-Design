# Daily Research — 2025-08-24

**规范：** V3
**窗口：** 2025-08-23 ～ 2025-08-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T21:18:18+08:00

## 1. 结论

本窗已归并 **1 个项目家族**，已独立复核其 **5 个窗内事件、4 个证据单元**的审阅。llama.cpp 最重要的变化是拆开原先绑在一起的执行条件：MoE 索引工作可以独立选用 subgroup 路径，不必把 cooperative matrix 当作唯一资格；图提交允许无依赖节点重叠，但必须先核实际 buffer 别名和临时区复用。WebGPU 量化和 gpt-oss 结构化输出各有独立的可用边界，这些都是版本限定的实现/提案，不是独立测得的服务性能。

arXiv 按 2025 当期公告规则、官方 OAI 定点回放及两侧具名正控，没有本窗常规公告。该判断不代替其他 13 个每日来源；历史回放限制及腾讯混元停止项独立记录。不合并旁日，不声称无遗漏。

Books 已实际整合两处：[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#执行计划的下一阶段可移植语义局部精度与闭环验证) 拆分索引原语与矩阵指令的执行资格；[Ch51](../../../../books/part-05-inference-system/51-sglang.md#L199) 拆分消息包络与最终载荷的约束。两处均独立写后通过；同步与 WebGPU 量化已有覆盖，不重复改书。

## 2. 来源覆盖

原始请求、可复查停止点、具名排除见 [SOURCES](../_sources/daily-20250824/SOURCES.md)。下列缺口不支持「零命中」或覆盖通过。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 首页/索引、Research/Engineering sitemap；Model Release Notes 08-07 后跳至 09-12，GPT-5 原件为 08-07 | 受阻 | Research 归档无本日发布日期切片；模型日志不代替它。 |
| SRC-ANTHROPIC | Research/News 首屏及 Claude Release Notes 八月段，08-21 后到 08-26；Opus 4.1 是 08-05 | 受阻 | 产品日志已查，Research 历史日级片段未恢复。 |
| SRC-GOOGLE-AI | DeepMind Research/Blog、Google Research Publications 的 year 参数、官方八月回顾与 Vertex；Gemini Live 08-20，Flash Image 08-26 | 受阻 | Google Research 2025 视图未给窗内出版清单。 |
| SRC-META-AI | FAIR Research、Blog/Publication 首屏及官方主题补检，DINOv3 两份原件均为 08-14 | 受阻 | 未取得 FAIR 原目录的本日抽取。 |
| SRC-QWEN | Blog 首页到 08-19/08-04，第二页已是 07-22；Qwen-Image-Edit 权重历史跨过本日 | 已检查 | 无窗内合格记录。 |
| SRC-DEEPSEEK | 官方 Research/API Changelog 08-21→09-22；V3.1 08-22 08:30Z 工具说明与 08-26 08:14Z 配置各在窗外 | 已检查 | 无窗内合格记录。 |
| SRC-MOONSHOT | Kimi Blog 08-01/08-22 Turbo→09-05、Kimi 官方项目；核 Turbo 全文只披露产品吞吐/价格 | 已检查 | 无窗内合格记录，未把提速宣传当机制。 |
| SRC-TENCENT-HUNYUAN | 用户与 State 授权停点；无请求，不检查替代入口 | 受阻 | 待用户明确解除或在不访问源的条件下提供有日期的官方原件。 |
| SRC-ZAI | Research 1–2 页到 2025-12-07 已无更多；Release Notes 下探 09-30、GLM-V 作者仓具名 08-11 | 受阻 | 现行 Research 历史目录不到 08-23。 |
| SRC-BYTEDANCE-SEED | Research/Publication；2025 官方年度 API 的论文与博客首批均跨窗；Seed-OSS 权重精确历史到目标窗两侧 | 已检查 | 本窗未见同家族新模型发布；llama.cpp 接入独立处理。 |
| SRC-BAIDU-ERNIE | 技术博客 Research 历史序列 FastDeploy 2.0 08-14→ERNIE 4.5 推理 09-12，及 ERNIE Releases | 已检查 | 已检查范围无窗内增量。 |
| SRC-XIAOMI-MIMO | MiMo 站、官方仓与 7B 权重历史；后者 2025 年公开记录到 06-05，下一跳 2026-10 | 受阻 | 主站无可回放的本日技术博客条目。 |
| SRC-MINIMAX | 中英文 Blog、Agent Tech Blog 与作者仓；官方 Speech 2.5 是 08-07，Hailuo 02 是 06-18 | 受阻 | 当前技术博客没有完整的当期日级切片。 |
| SRC-ARXIV | 2025 公告规则、官方 OAI 本日 `cs` 回放及两侧具名原件；DataCite 同窗登记 0，查 08 月官方例外 | 已检查 | 无本日逐日 RSS/邮件确档；不据此断言排除未归档特例。 |
| SRC-LLAMA-CPP | 实际按需触发；官方主线与 b6248–b6258 边界、公开 PR 精确时间、相关不可变 patch | 已检查 | b6252/3/6 release 404，CI 或主线不充当正式发布；无现存待审核心材料。 |

其余按需无具名触发，每周组未扫。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：Vulkan 调度、MoE 索引、WebGPU 量化与结构化输出](https://github.com/ggml-org/llama.cpp/commits/master/?since=2025-08-22&until=2025-08-24) | 2025-08-23 | 从保守串行与单一能力判定转为显式数据冲突和分支资格；另核格式消费与协议约束。2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#执行计划的下一阶段可移植语义局部精度与闭环验证)、`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#L199) 两处独立写后通过；其余两项已有覆盖。 |

## 4. 证据与知识整合

### [llama.cpp：Vulkan 调度、MoE 索引、WebGPU 量化与结构化输出](https://github.com/ggml-org/llama.cpp/commits/master/?since=2025-08-22&until=2025-08-24)

- **#15427/b6251、#15524 初始公开提案。** 用 workgroup 内按 subgroup 收集同 expert 的 row ID，不改 router。初始 patch 的 shader flags 和选路明确分开 coopmat 与 subgroup；能力记录不明时不能据此承诺可运行。完整 subgroup/size 门槛、合并和 b6264 均为后续，编辑过的首帖基准不能倒填初始 patch。Books 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#执行计划的下一阶段可移植语义局部精度与闭环验证)，只采用索引原语与矩阵能力独立择路。已核实际正文与章节两侧。
- **#15489/b6254。** 未同步依赖按物理 buffer/view 区间记录；保护复用 scratch，仍在冲突处插屏障。作者 `tg128` 对照不能独立量化 overlap 或保证所有驱动正确。Books 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的 tile graph 段已明确逻辑无依赖不等物理 buffer 可覆盖。
- **#15440/b6249。** WebGPU storage buffer 对齐与逻辑视图偏移分开，并区分不同量化 kernel 合法域；无端到端吞吐或全 dtype 认证。Books 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 从表示压缩到可执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) 已明确表示、装载解包和硬件 execution gate。
- **#15494/b6248。** Harmony 通道包络保留可选 analysis，在 final payload 上施加 schema；tools 非空的另分支可替换 grammar。作者只给一组 JSON 示例，不能签任意 schema 或工具组合。Books 整合：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#L199)，只采用消息包络与载荷 schema 的作用域，不声称 SGLang 用此实现。已独立写后通过。

精确 commit、基准条件、代价、反证、拟稿见 [EVIDENCE](../_sources/daily-20250824/EVIDENCE.md)。以上没有本地复现，不是生产性能或安全保证。

## 5. 缺口与下一步

- **本窗终态保留项**见下，不用于正面证据、Books 或无遗漏断言；仅按列出的条件定点重开。
- **授权外部停点：** SRC-TENCENT-HUNYUAN 仍未访问。可接受材料是用户明确解除停点，或用户直接交付覆盖 08-23 BJT 的官方日期目录/具名正文（不请求用户绕过停点）；届时仅重开该来源和由其改变的贡献/Books，不重跑本日其他来源。
- **历史原件保留项：** OpenAI Research、Anthropic Research、Google Research、Meta FAIR、Z.ai Research、MiMo 和 MiniMax 的精确 08-23 BJT 发布清单没有恢复；§2 和 [SOURCES](../_sources/daily-20250824/SOURCES.md#非-arxiv-按入口核查) 逐源给入口和已获范围。接受各自当日分页快照、官方 feed/版次、有明确日期的具名原文或作者原始公开事件；仅重开该源的局部历史切片，不把现行首页当零命中。未发现须补日期才可入选的具名研究材料。
- **arXiv 例外保留项：** 当前 OAI 回放不是当日 mailing 原档。如取得 08-23 BJT 官方分日 feed/邮件、临时公告或具名替换/撤回信号，只重开受影响项；两侧正控及后续 release 不迁入本日。

## 6. 复核

复核者：主会话（非日报作者，整日复核）；Epicurus（非书稿作者，两处实际写后）。

结论：通过

复核覆盖 14 个每日来源、一个实际触发源和全部一个家族的五个事件。主会话复算 b6248、b6249、b6251、b6254 在 08-23 BJT，b6258 在次日；复读 #15524 初始补丁及 #15427/#15489/#15440/#15494 精确合入补丁。重要排除 #15393 与 #15526 分别是局部兼容、既有上游修复触发的开关，不因未合入而自动排除。分层抽查 b6250 测试容差、b6257 已有模型移植、Kimi 速度公告与 Seed-OSS 原发布归属；不称全部普通条目重读。复算当期 arXiv 规则及原始 OAI/DataCite 响应，区分常规公告与不可恢复的历史例外；历史源缺片和腾讯停查按 §5 隔离。Epicurus 实读两处正文、邻文、章末注及精确补丁，确认资格拆分和载荷约束，没有赋予未实测速度或任意组合保证。

机械检查：V3、限定范围 Markdown 链接与 diff 空白检查通过。校验器只检查结构与可判定一致性。
