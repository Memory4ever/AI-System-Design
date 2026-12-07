# Daily Research — 2025-05-18

**规范：** V3
**窗口：** 2025-05-17 ～ 2025-05-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:12:47+08:00

## 1. 结论

本窗没有 arXiv 例行公告；两套 Agent 工件和两个独立推理代码库仍有实际公开事件。llama.cpp 上游把已接纳的流式请求耗尽上下文与超长输入拒绝分开；一个独立 fork 则把 CPU FlashAttention 的编译裁剪与运行时功能分开。LifelongAgentBench 和 HALO 当天公开的分别是实验基架和补充实验，不能用对应论文的提交日或后来报告的成绩填充本窗。

本窗 4 个材料家族完成审阅和独立复核：1 项对可见协议变化定点深入、3 项标准审阅；均未运行或复现实验。Books 已有覆盖 1 项、仅报告 3 项，无书稿改动。腾讯混元访问停止及部分机构历史目录缺失已隔离，不据此称无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research，五月 API 更新临窗切片及 [05-16 Codex](https://openai.com/index/introducing-codex/) / [05-21 Responses API](https://openai.com/index/new-tools-and-features-in-the-responses-api/) 官方公告。 | 已检查 | 仅约定主题及可见日期，官方日期级原口径。 |
| SRC-ANTHROPIC | Research、News 与 Claude/Agent/可靠性域内检索首批，核 [05-22 Claude 4](https://www.anthropic.com/news/claude-4) 原件。 | 受阻 | 没有恢复 2025-05 研究逐日目录；可见切片未提供具名窗内原件。 |
| SRC-GOOGLE-AI | DeepMind/Research 当前目录和 Google Research Blog 五月筛片到 05-01；核 05-14 AlphaEvolve 和 RAG，限定模型、多模态与系统主题。 | 已检查 | Blog 不代替论文完整存档；用户停查的指定 Google OpenReview 原件未访问。 |
| SRC-META-AI | FAIR 及 Meta Blog 第 3 页，定向辨识 05-14 FAIR、05-21 Llama Startup Program 等叙事与技术事件。 | 已检查 | 检查限于待查主题和现有临窗切片，混排归档不是本窗历史论文全集。 |
| SRC-QWEN | 官方 Blog 到 04-29 Qwen3，Qwen3 主分支时间页按 UTC 过滤到页末。 | 已检查 | 无窗内具名新技术事件；仓库分支切片不是完整组织事件档。 |
| SRC-DEEPSEEK | 官网、模型 changelog 03-24 V3 至 05-28 R1，V3/R1 具名主分支日期页。 | 已检查 | 无窗内具名新技术事件。 |
| SRC-MOONSHOT | Kimi 05-06 博客与 05-20 changelog 之间的相关更新，MoonshotAI 组织入口及 Kimi-VL 具名主分支时间页。 | 已检查 | 无窗内具名新技术事件；不宣称全组织历史档。 |
| SRC-TENCENT-HUNYUAN | 按访问停止要求未请求、搜索、转引或替代恢复。 | 受阻 | 未检查，不能判定零命中；不用于覆盖断言。 |
| SRC-ZAI | Research 当前目录和第 2 页、Release Notes、GLM-4 定点查看。 | 受阻 | 旧日期最低只见 2025-12；未恢复本窗官方研究日期切片。 |
| SRC-BYTEDANCE-SEED | 官方 Research、论文目录、foundation Blog 05-13/05-19 切点，Seed1.5-VL 有界主分支页；追到 [PMA 05-17 官方摘要](https://seed.bytedance.com/en/public_papers/model-merging-in-pre-training-of-large-language-models) 的全文链接。 | 受阻 | 未恢复历史论文目录的完整主题切片；PMA 摘要不含独立全文，所链 arXiv 精确 v1 归 BJT 05-20。 |
| SRC-BAIDU-ERNIE | 文心中文 Blog、06-30 ERNIE 4.5 公开说明及 PaddlePaddle/ERNIE 有界分支记录。 | 已检查 | 当前博客不作 5 月逐日档；具名分支无本窗记录。 |
| SRC-XIAOMI-MIMO | Paper 切片至 05-12 报告、MiMo 版本更新及有界主分支日志。 | 已检查 | 无具名窗内增量；原始日期依各官方页面。 |
| SRC-MINIMAX | 英中 Blog、Agent Tech Blog、官方组织及 MiniMax-01 主分支日期页，核 Speech 02 两个官方页面日期。 | 已检查 | 可读切片只有 05-16 产品稿等窗外事件；非 5 月逐日完整目录。 |
| SRC-ARXIV | 历史官方公告日程、24,878 个 `2505.*` DataCite 记录的登记时间检查、主题首批及 3 篇精确 v1/DOI 定点核查。 | 已检查 | 无例行公告，所存注册记录无异常落窗；这不是逐篇初筛量，也不排除作者另行公开、旧 DOI 修订或没有 DOI 的早稿。 |
| SRC-LLAMA-CPP | 已触发。官方 master 日期页得到 9 条窗内提交，核 #13577、#13554 与具名排除原件。 | 已检查 | 采公开合并，不推定二进制随之发行；未运行测试。 |
| SRC-MLSYS | 仅验证 [当地 05-12～15 会期](https://mlsys.org/Conferences/2025)和 2025 proceedings 入口。 | 未触发 | 无本窗新增 proceedings 正信号；不以会期倒推全文公开。 |
| 表外：[ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp/pull/429) | 作者 PR #429、公网合并时刻、merge 的固定补丁及分派代码。 | 已检查 | 独立 fork，未扩扫其全部历史。 |
| 表外：[LifelongAgentBench](https://github.com/caixd-220529/LifelongAgentBench) | 追命名线索到公有 GitHub repo/main 建立及其精确初始版本。 | 已检查 | 仓库事件仅证明对应工件；不证明全文首公开，未验证全量初期历史。 |
| 表外：[HALO](https://github.com/23japhone/HALO) | 追命名线索到公开 GitHub push，与窗前精确 head 比较。 | 已检查 | 只证明对应工件增量；不证明全文首公开。 |
| 补检：[Hugging Face Papers](https://huggingface.co/api/daily_papers?date=2025-05-17) | 目标日 API HTTP 200 空数组，加单日主题检索首批，具名线索追官方原件。 | 已检查 | 只用于发现，不证明论文和作者发布完整性。 |

没有扫描每周来源；除上表外未见实际触发的按需来源。查询、停止点和原件见[来源记录](../_sources/daily-20250518/RESEARCH.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：禁用 context shift 时的流式结束语义](https://github.com/ggml-org/llama.cpp/pull/13577) | 2025-05-17 | 区分请求接纳前的长度错误与已生成后的正常长度截断；2 + 2 + 2 = 6。因调用者可见的正确性契约变化定点深入；同家族另记 Vulkan 单行分派。 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#一次端到端请求)。 |
| [ik_llama.cpp：IQK CPU FA 编译选项](https://github.com/ikawrakow/ik_llama.cpp/pull/429) | 2025-05-17 | 将专门化 kernel 纳入构建和运行时能力解耦，给低构建预算部署保留通用回退；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：特定 fork 构建及 fallback 边界，不据此给出通用性能选择。 |
| [LifelongAgentBench：作者公开初始实验工件](https://github.com/caixd-220529/LifelongAgentBench/tree/bdbfa8ee3a609c7416f3562a880b91ddf1895752) | 2025-05-17 | 从独立题目判分推进到按样本序列保存会话、显式比较前序轨迹的配置；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：已核协议工件，不用静态实现论证有效学习、外部状态可恢复或跨环境收益。 |
| [HALO：作者随仓库推送的局部消融](https://github.com/23japhone/HALO/blob/1f2041c2cffbcdbb6028e48214a1e6e0597a502d/README.md#experiments) | 2025-05-17 | 原有层级路径新增同模型的组件移除评价图和结果，可定点检查规划和提示改写是否影响分数；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：有限设置的实验证据，不替代等预算 search/单 Agent 对照。 |

## 4. 证据与知识整合

### [llama.cpp：禁用 context shift 时的流式结束语义](https://github.com/ggml-org/llama.cpp/pull/13577)

GitHub 的实际合并发生于北京时间 05-17，精确补丁在 decode 后检查 `!ctx_shift` 与 slot 剩余位置，设置 `STOP_TYPE_LIMIT` 并清除继续生成标记。原有用例仍要求超长输入报错；新增 `/v1/completions` 流式用例在收到 `finish_reason=length` 时检查已缓冲非空输出，却没有断言一定收到该结束片段。因此用补丁的终止分支核实接口选择，不把单测当作完整运行证明。[Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#一次端到端请求) 的 Admission 处理接纳前长度限制，Streaming 与完成处理系统停止和可见终止语义；现有章涵盖设计分责，PR 作为具体版本例子。

同家族 [#13554](https://github.com/ggml-org/llama.cpp/pull/13554) 是另一个独立窄点：Vulkan 对单 query row `N==1`，若原本会走 cooperative matrix 2 则走 scalar FA。这能核实为形状与后端派发条件，不是已验证加速；PR 未给足以接纳性能结论的硬件、配置或测量。不把同窗 Metal 模板扩展或 parallel 样例开关混算成该收益。[版本、证据及排除样本](../_sources/daily-20250518/RESEARCH.md#llamacpp-与-fork精确合并)

### [ik_llama.cpp：IQK CPU FA 编译选项](https://github.com/ikawrakow/ik_llama.cpp/pull/429)

在 `b3036a8` 的 [补丁](https://github.com/ikawrakow/ik_llama.cpp/pull/429.patch) 中，CMake 选项 `GGML_IQK_FLASH_ATTENTION` 默认 ON；OFF 编译时省去这组 IQK CPU 专用实现。运行时仍可请求 FA；固定提交中的 IQK 入口在关闭时返回 `false`，CPU 调用方只在 IQK 返回成功时提前退出，否则保留已有 ggml 路径。不能把这个 fallback 推成所有配置兼容、输出数值相同或速度可接受。作者报告同一台机器上单个翻译单元的开关前后观测，未披露完整构建条件、重复次数或端到端运行时对照；没有采用性能数字或改 Books。

### [LifelongAgentBench：作者公开初始实验工件](https://github.com/caixd-220529/LifelongAgentBench/tree/bdbfa8ee3a609c7416f3562a880b91ddf1895752)

公开的是代码工件而非论文：[05-17 公开事件](../_sources/daily-20250518/RESEARCH.md#作者工件的公开事件与证据边界)记录了仓库与主分支建立。精确根稿的 `run_experiment.py` 按配置中的样本顺序运行，逐项保存 session 和回调状态；恢复时以已存 sample ID 过滤，再执行剩余顺序并恢复回调。最终把 ID、sample status、evaluation record 交给各 Task 的 scorer，DB 另外分技能、难度与整体汇总。同一 DB/Llama-3.1-8B 有 standard 与 previous-sample 两套配置；后者增加历史样本回调，指定历史样本数量和不同 history 输入，不等同运行时自行持久学习。根稿未附配置引用的 DB 题集和 history 文件，且分别写 session 和回调；所以只核协议实现，不声称原样可运行、两个配置只变一项、崩溃恢复一致、外部环境恢复或重现准确率。晚来的 arXiv 结果留真实归属日。

### [HALO：作者随仓库推送的局部消融](https://github.com/23japhone/HALO/blob/1f2041c2cffbcdbb6028e48214a1e6e0597a502d/README.md#experiments)

前一天已公开的方法和消融脚本不计本窗贡献。本窗的公开 push 在 README 增加配置说明、HumanEval pass@1 与 MMLU/MATH accuracy 结果，以及分别移除 prompt refinement 和高层 planner 的评价图。[HumanEval 图](https://github.com/23japhone/HALO/blob/1f2041c2cffbcdbb6028e48214a1e6e0597a502d/assets/ablation_study.png)比较同为 GPT-4o 的完整、去改写、去分解配置，消融脚本使用相同的功能判分入口。去掉组件也可能改变搜索和生成预算；模型快照、等 token/分叉预算、逐次结果及波动未披露，不从平均列推断显著性。不采用无法独立读定的精确图表值，也不把选择性消融称为单独的 MCTS 收益或原论文首次公开。[前后快照和公开推送锚点](../_sources/daily-20250518/RESEARCH.md#作者工件的公开事件与证据边界)

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得对应的原始材料，或用户明确解除停查后定点重开：

- `SRC-TENCENT-HUNYUAN` 与用户停止的 Google OpenReview 指定原件：未访问或替代恢复；仅在用户明确恢复后重开对应源与窗内原件，不影响其他已确认事实。
- [Z.ai Research](https://www.zhipuai.cn/zh/research?page=2)、[Anthropic Research](https://www.anthropic.com/research)、[Seed 论文目录](https://seed.bytedance.com/en/public_papers)：现行目录未能完整恢复目标日对应主题；Z.ai 可见条目只到 2025-12，其余以各自公开的临窗日期切片、域内定向查询与具名原文补查。取得对应带日期的官方历史目录或目标窗原始材料时，只重开受影响切片，不当作源的零命中。

不属于本窗：LifelongAgentBench 和 PMA 的 arXiv v1 由联合界归 05-20；HALO arXiv 已确认晚于本窗，但两界不足以确定唯一后续归日。PMA 05-17 官方介绍只链接晚公开的同一 arXiv 记录；若得到另外独立公开的完整早稿，仅定点重新判定其归属，不按摘要日期领入本窗。

## 6. 复核

复核者：`/root/audit_20250518`（独立日级）；`/root`（首批准入校准）

结论：通过

独立核查 4 个家族、三次合并的原始时间与补丁、两项作者工件的精确提交记录和公开事件口径；回算 arXiv 月登记范围并核三条相邻精确 v1，抽查四个上游变更的非采用理由。修正流式单测没有断言一定收到结束片段、HALO 当天新增的是实验披露而非原有脚本，并移除未独立读定的图表数值。核实 Ch42 已覆盖输入接纳与终止语义分责，无需改书。未重扫机构宽列表、整包事件档或停查来源。V3 及限定文件空白检查通过。
