# Daily Research — 2025-08-11

**规范：** V3
**窗口：** 2025-08-10 ～ 2025-08-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:37:00+08:00

## 1. 结论

确认并审阅 1 个窗内候选家族：llama.cpp `b6123` 在既有通道并行上改变了 Mamba-1 CUDA 的状态驻留和输入搬运，不是新的时间轴 scan。开发阶段对照不能证明所发二进制的数值正确性或线上收益。对照 Books 现有论点后判为仅报告，不改书。14 个每日源和一个实际触发源均经有界检查与独立复核；GLM-4.5V 当时可见性和无法回溯的历史目录已隔离，不据此声称全覆盖。

## 2. 来源覆盖

逐源实际入口、正控、日期口径及停止位置见[本日来源笔记](../_sources/daily-20250811/NOTES.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research Index 近窗存档读到 08-07，官方 RSS 08-07 → 08-12 无条目；card 检查至 08-13 | 已检查 | 快照在窗口内，RSS 仅覆盖已收录条目，不是全研究目录证明 |
| SRC-ANTHROPIC | 08-11 近窗 Research 快照、当前七专题和 News；08-09 研究主文、08-12 News 均窗外 | 已检查 | 历史快照 HTML 不含可逐项核读的文章列表，结论用当前专题和原件 |
| SRC-GOOGLE-AI | DeepMind Publications 08-08 快照、Blog 第 6 页八月批次、Google Research 八月博客 08-07 → 08-12、Pubs 限年及近窗主题补检 | 受阻 | Pubs 未提供可信日级枚举，见 §5；博客检查保留 |
| SRC-META-AI | Publications 第 7–8 页跨 08-05/08-12，核 Research/Blog 原文与 DINOv3 日期 | 已检查 | 目录非完全按日期排序，不作全库否定 |
| SRC-QWEN | Blog 08-04 → 08-19、Publication 与官方组织模型目录的近窗切片 | 已检查 | 博客段未见本窗发布；不把上传时间作公告 |
| SRC-DEEPSEEK | 官网 Research 入口、API 更新日志的 V3 系列时间段及官方模型目录 | 已检查 | 所获记录未发现本窗事件 |
| SRC-MOONSHOT | Kimi 平台 Blog 08-01 → 08-22；官方模型目录覆盖 2025-02 至今 | 已检查 | GitHub 仓库创建定向查询 403；博客与模型目录不覆盖全部静默 artifact |
| SRC-TENCENT-HUNYUAN | Research 两个公开列表参数分别读至 12/12、14/14；补官方产品 2025-08 段、API 08-01 → 09-11、T1/组织仓及模型原件 | 受阻 | 现行 Research 无 2025 旧列表，见 §5；未将此当作零结果 |
| SRC-ZAI | Research 分页至重复终点、官方 release notes、GLM-V 公告和 BF16/FP8 版本史；明确 08-11 发布，08-10 确认上传 | 受阻 | 当日匿名可见缺证，见 §5；发布日期确定的公告不回填 |
| SRC-BYTEDANCE-SEED | 08-17 的官方论文目录快照实读 08-04 → 08-13；现行五类官方 Blog 夹窗，回查 M3-Agent 原文与组织模型目录 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | ERNIE 官方 Research 历史片段 06-30 → 08-14、官方模型列表 | 已检查 | GitHub 定日提交接口 403；不把分支提交当发布 |
| SRC-XIAOMI-MIMO | 官网 Release、项目 08-08 精确 README 公告、HF README 历史及 08-09 已有精确型号衍生制品 | 已检查 | 08-10 第三方介绍不是新事件；不推断精确匿名首发时刻 |
| SRC-MINIMAX | 英/中文 Blog、Agent Tech Blog、官方 Models/APIs 历史段与 News 08-07、08-11 原件 | 受阻 | 旧技术新闻目录不能完整回溯，见 §5；已核模型和 API 历史段 |
| SRC-ARXIV | 2025 年当时官方日程、12 分类非空月档、两侧公告快照和具名正控；窗内无正常公告槽 | 已检查 | 不用提交时间或空检索推导无发布；非计划例外以原公告为准 |
| SRC-LLAMA-CPP | 本窗二进制发布触发按需；相邻 `b6122`、`b6123`、`b6124` 官方页及合并变更 | 已检查 | 1 个候选；证据与 Books 处置已独立复核 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp b6123: CUDA SSM scan](https://github.com/ggml-org/llama.cpp/releases/tag/b6123) | 2025-08-10 | 保留 Mamba-1 的顺序递推和通道并行，将 A/本地状态改为线程局部存储，并在有限 token 数上特化；2 + 1 + 2 = 5 | 深入完成 | 仅报告：局部版本改动，见下 |

## 4. 证据与知识整合

### [llama.cpp b6123: CUDA SSM scan](https://github.com/ggml-org/llama.cpp/releases/tag/b6123)

- 发布时刻 `2025-08-09T18:42:42Z`，即 08-10 02:42:42 BJT；本次收的是打包发布，不是 5 月 PR 初次公开。[精确提交](https://github.com/ggml-org/llama.cpp/commit/79c1160b073b8148a404f3dd2584be1606dccc66)的 F32 Mamba-1 路径将 A、递推状态放在线程局部数组，按通道并行、每通道沿时间顺序计算；B/C 由同块线程共享。CUB 在特定 CUDA 版本做 warp-transpose 读写，其他分支有标量路径；`n_tok` 1–8 有模板特化，更长走动态循环。这里的 CUB 不是时间轴 prefix scan，Mamba-2/Falcon-H1 的另一路 dispatch 也不在此次修改之内。
- [PR 的开发对照](https://github.com/ggml-org/llama.cpp/pull/13291)限 RTX 3090、Falcon-Mamba 7.27B BF16、CUDA 全层配置，在 `pp512`/`tg128` 分测下给出局部吞吐证据。带 CUB 与不带 CUB 的对照表明重排和库原语不能混作一个增益；数据不绑定最终 tag 的完全相同实现。模型级质量、在线并发与 SLO 未验。精确源码中跨迭代共享 B/C 的读完再写需要独立正确性检查，不能从吞吐反推无误。
- 只读比较：[MODEL-LONG-CONTEXT / Ch22 的 SSM 段](../../../../books/part-02-model/22-long-context.md#ssm把累加器推广为有动态的状态)已区分同一递推的执行方式、时间轴 scan 的结合律与实际性能；[INFER-TENSORRT-LLM / Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)已有布局、驻留、同步/状态与数值验证的分责。旧版已通道并行，实际差额是一个 Mamba-1 kernel 的线程局部布局与 dispatch，不改变章节的设计选择。静态正确性疑问未闭，不将此发布作为 Books 正面设计范例。无待写差额。

## 5. 缺口与下一步

以下均为**本窗终态保留项**，不支持正面证据、Books 或无遗漏断言；取得所列原件再定点重开。

- [Google Research Pubs](https://research.google/pubs/?year=2025)：年过滤与主题补查不能枚举 08-10 独立发表的论文；官方博客覆盖不代替 Pubs。有跨过目标日的原始目录或具名研究原件时重开该来源。
- [腾讯混元 Research](https://hunyuan.tencent.com/research)：当前两个公开列表都止于 2026；产品及 API 历史不能证明独立论文目录覆盖。取得夹住目标日的旧 Research 全部目录或具名官方论文原件时重开。
- [MiniMax 技术新闻](https://www.minimax.io/blog)：现行技术博客未跨旧窗口，模型及 API 历史不能代替旧新闻。取得覆盖该日的历史技术目录或具名官方原件时重开。
- [GLM-4.5V BF16/FP8](https://github.com/zai-org/GLM-V)：08-10 BJT 有文件上传，官方公告为 08-11。以窗末为目标的存档可用性查询，BF16 无可用捕获、FP8 最近为 08-13；不能据此否定可能更早的公开。只有恢复窗内匿名可见快照、厂商当日公开链接或平台可见性事件，并对齐精确制品版本，才重开。
- `b6123` 的静态正确性疑问不影响其正式发布日期与变更识别；仅当有对照精确发布版本的数值/同步验证，才重开性能或正确性判断。本次不写 Books。

## 6. 复核

复核者：主会话（独立于日报作者 Lorentz）

结论：通过

- 逐源核对 14 个每日源和一个触发源的入口、时间边界及停止理由；独立抽核 arXiv 两侧批次、OpenAI RSS、Google Research 当月博客及 Seed 论文目录。其余已检查项以逐源来源笔记为据，未逐条重读机构全量历史档案。改列三个不能回溯完整的目录为受阻；不以旁路覆盖扩大结论。
- 复核有日期冲突的两条排除线索：GLM-4.5V 上传记录缺窗内可见性，保留；MiMo-VL 2508 的厂商公告改动与窗前同型号实际派生制品独立成立，窗内介绍不形成新事件。arXiv 无常规公告不等于已证明全网无发布。
- 独立复核全部 1/1 候选：正式 release 时间、精确 CUDA 合并源码与 PR 对照条件均匹配；旧实现已做通道并行，不能把线程局部布局写成新 scan。按 Ch22、Ch49 的现有具体论点核对仅报告处置；无 Books 正文修改，无最终 tag 性能或正确性背书。
- V3 结构与一致性校验、本地文件链接和锚点检查通过。
