# Daily Research — 2024-02-18

**规范：** V3
**窗口：** 2024-02-17 ～ 2024-02-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:10:37+08:00

## 1. 结论

本窗保留并深入审阅 1 个家族：llama.cpp 将 Vulkan/ROCm 源合入主 `ggml` 构建目标，同时收紧 ROCm 依赖检查；同一合入引入 SYCL 宏拼写回归，窗外精确补丁已修正。静态差分不证明性能或部署成功，Books 仅报告、无写入。arXiv 两份窗内存档均为前一公告批次；机构历史覆盖限制见 §5，不把缺档算零命中。

## 2. 来源覆盖

实际查询、边界样本与回放哈希见 [当日发现记录](../_sources/daily-20240218/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [02-18 Research 回放](https://web.archive.org/web/20240218053257id_/https://openai.com/research)首项 Sora 02-15；按 [News RSS](https://openai.com/news/rss.xml)日期复算，本窗 0 | 已检查 | 限可见研究索引和 RSS |
| SRC-ANTHROPIC | [02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)、[02-10 Research](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)与 [03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)正文可读；最晚可见研究公告为 01-14 | 已检查 | 限同期可见研究及新闻目录 |
| SRC-GOOGLE-AI | [Research 二月博客](https://research.google/blog/2024/02/)7 条间夹 02-14/21；[DeepMind Publications 第 6 页](https://deepmind.google/research/publications/page/6/)夹 02-15/18；另实读 [02-16 Google Publications 首屏](https://web.archive.org/web/20240216035518id_/https://research.google/pubs/)15 个论文卡 | 受阻 | 两个日期索引本窗无项；普通论文库首屏无逐日公开字段，未恢复当窗逐日切片 |
| SRC-META-AI | 窗内 [02-17 FAIR Research](https://web.archive.org/web/20240217053129id_/https://ai.meta.com/research/)仅精选和主题；[窗前 Publications 首屏](https://web.archive.org/web/20240215174934id_/https://ai.meta.com/results/?content_types%5B0%5D=publication)实见 24 卡，首项日期 02-14；V-JEPA 官方发布稿为 02-15 | 受阻 | 近窗未恢复后续分页，窗前首屏不替代本窗逐日覆盖 |
| SRC-QWEN | [02-20 官方 Blog 回放](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/)首项 Qwen1.5 02-04，后为 01-25/23；本窗无链接 | 已检查 | 限已核的官方同期编辑目录 |
| SRC-DEEPSEEK | DeepSeekMath 精确窗内 README 路径历史、arXiv 版史及模型/训练定点查询；[02-22 官网归档](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)只有 Chat/API 入口 | 受阻 | 缺可按日核对的同期技术目录；提交字段不是首公开证书 |
| SRC-MOONSHOT | Kimi 平台首屏与当窗长上下文、模型定点查询；[02-14 UTC 原站归档](https://web.archive.org/web/20240214200505id_/https://kimi.moonshot.cn/)是产品壳 | 受阻 | 未恢复可按日核对的早期技术正文目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问、不恢复 | 受阻 | 按授权排除 |
| SRC-ZAI | 首选 Research 不可读；官方 About 与 GLM/多模态当窗定点替代 | 受阻 | 未恢复 2024-02-17 论文目录 |
| SRC-BYTEDANCE-SEED | 官方论文目录、当窗主题检索、2024 年论文和技术博客接口双向排序均读至末页；只恢复两条日期在 10/12 月的技术博客 | 受阻 | 接口有总数但未返回绝大部分条目；第三方月份线索无同期官方原件 |
| SRC-BAIDU-ERNIE | 官方博客跳转、ERNIE 4.5 仓库、当窗文心训练与架构定点搜索 | 受阻 | 无同期对应目录 |
| SRC-XIAOMI-MIMO | 小米法定业绩披露确认首个 MiMo 推理模型 2025-04 引入 | 不适用 | 该 MiMo 来源尚未存在 |
| SRC-MINIMAX | 中文博客跳转及当窗 abab、模型查询；官方 08-31 Partner Day 窗外 | 受阻 | 无同期技术博客目录 |
| SRC-ARXIV | 总 CS 限定日切片，02-17 两份存档均是 02-16 榜，三段 366/84/242、无下页；DataCite 新登记为 0，有相邻非空对照 | 已检查 | 回放是两个观测点，未证明特殊临时事件或其他渠道绝无发布 |
| SRC-LLAMA-CPP | 按需触发，主线提交 UTC 02-16 16:00 至 02-17 15:59:59，第 1 页 1 条，读 PR 和精确 patch | 已检查 | 不覆盖分支或普通 PR 开发活动；未构建 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #5525：Vulkan/ROCm 构建目标合并](https://github.com/ggml-org/llama.cpp/pull/5525) | 2024-02-17 | 从分别构建后端对象库改为并入核心构建目标，同时改变显式 HIP 配置的缺依赖行为并暴露后端宏选择的回归；2 + 1 + 2 = 5 | 深入完成 | 仅报告：限该版本构建契约与回归，无章级机制增量 |

## 4. 证据与知识整合

### [llama.cpp #5525：Vulkan/ROCm 构建目标合并](https://github.com/ggml-org/llama.cpp/pull/5525)

[合入 API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5525)的 `merged_at` 为 `2024-02-16T17:05:56Z`，即北京 02-17 01:05:56；PR 创建仍在北京 02-16。对读[父版本](https://github.com/ggml-org/llama.cpp/blob/d2819d5577b35507be83d0c3f4d2d3c0ab1488ca/CMakeLists.txt)与[合入版本](https://github.com/ggml-org/llama.cpp/commit/5bf2b94dd4fb74378b78604023b31512fec55f8f)：Vulkan/ROCm 源由独立对象目标并入 `ggml OBJECT`；`LLAMA_VULKAN` 分支找不到库仍只告警，不适用于独立的 Kompute 路径；显式 `LLAMA_HIPBLAS` 对 HIP/hipBLAS/rocBLAS 改为 `REQUIRED`，仍拒绝静态链接。

同一精确版本的 CMake 误定义 `GML_USE_SYCL`，而 `ggml.c`、`llama.cpp` 仍判 `GGML_USE_SYCL`；只由前者提供宏时不会进入预期保护分支。[#5555 后续补丁](https://github.com/ggml-org/llama.cpp/commit/f3f28c5395cd25b371617981b341616dbdd31e85)只改回该宏，作为窗外版本反证。未构建或上机，不据静态差分断定所有安装的构建/运行结果、实际回退路径、性能或 SLO。依赖失败行为和分支选择变化触发定点深入审阅。

Books 仅报告。`INFER-TENSORRT-LLM` [Ch49 执行计划的下一阶段](../../../../books/part-05-inference-system/49-tensorrt-llm.md#执行计划的下一阶段可移植语义局部精度与闭环验证)已把计划可实现性与性能排序区分，并要求目标环境中的端到端复测。本项新增仅落在该历史版本的构建目标、依赖失败路径与宏回归，不足以写成通用后端机制，未改 Books。

## 5. 缺口与下一步

- **本窗终态保留：** Google Research 普通论文库缺逐日字段；FAIR Publications 缺当窗日级目录或后续历史页；DeepSeek、Kimi、智谱、ERNIE、MiniMax 缺能定日的同期技术目录或具名原始正文；Seed 旧年接口返回不全，月份级线索缺同期官方文档和可核日期。仅在对应历史页、带日原始字段或具名作者原件恢复时定点重开，详见[独立核对](../_sources/daily-20240218/INDEPENDENT.md#来源及停止点)。这些缺口不支持正面证据、Books 或无遗漏断言。混元只在用户明确授权后重开；arXiv 仅以实际额外公告或具名重要修订的可核日期重开，不按提交日期移动归属。
- **窗外：** #5555 的提交者时间落在北京时间 02-19，本窗只引用它解释回归；DeepMind 02-18 的目录线索留给 02-19 报告核作者原件，不作为本窗候选。

## 6. 复核

复核者：Aquinas（非本日报作者）。

结论：通过

[独立日级复核](../_sources/daily-20240218/INDEPENDENT.md)核对 §§2–5、14 个每日源及实际触发的 llama.cpp；对 #5525、宏回归和 Books 处置实读精确版本，分层检查具名日期、贡献和证据权限排除。其余机构范围按实际原件及终态保留项限定，不将抽检当全量复核。V3 格式与一致性校验通过，不替代语义复核。
