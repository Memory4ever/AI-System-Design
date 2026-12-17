# Daily Research — 2023-09-18

**规范：** V3
**窗口：** 2023-09-17 ～ 2023-09-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T11:04:05+08:00

## 1. 结论

北京周日没有常规 arXiv 公告。保留 1 个独立复核的 llama.cpp 家族：CUDA peer access 在历史主线切换直接设备访问，作者特定负载的生成提速和 prompt processing 回退并存；原合入未用逐设备方向的 capability 返回值保护开关。另有 scratch 分配的设备归属纠错及 Windows CI 制品变化。Books 已有覆盖，无写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [公开 RSS](https://openai.com/news/rss.xml)最近 09-13 与 09-19，无 09-17 | 已检查 | 限 RSS |
| SRC-ANTHROPIC | [Research 09-13 近邻回放](https://web.archive.org/web/20230913123147id_/https://www.anthropic.com/research)，当窗查询仍只给该近邻 | 受阻 | 缺当窗 Research 日期目录 |
| SRC-GOOGLE-AI | [九月博客](https://research.google/blog/2023/09/) 09-15 与 09-21 之间无条目；[DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)夹住 09-11 至 09-19；Publications 近邻 20230922124758 | 受阻 | 博客和出版选集日期切片已定位；Google Publications 缺同期日切片 |
| SRC-META-AI | [FAIR 第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24) 09-12 至 09-19 无 09-17 | 已检查 | 限可见出版目录 |
| SRC-QWEN | 两默认分支实际查本窗均有效空、无续页；四个 HF 模型可见 30/36/50/25 条，窗内无修订 | 已检查 | 只限两分支、四模型文件切片 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)Availability 本窗查见 20231107151928 为最近抓取 | 受阻 | 非同期技术正文或制品证据 |
| SRC-MOONSHOT | [有效 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-16T16%3A00%3A00Z&until=2023-09-17T16%3A00%3A00Z)当窗空、无续页，官网最近抓取 20231210230844 | 受阻 | 缺同期实际站点目录 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [有效 ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-16T16%3A00%3A00Z&until=2023-09-17T16%3A00%3A00Z)空、无续页；Research 近邻 20260628180638 | 受阻 | 项目不能代机构同期 Research |
| SRC-BYTEDANCE-SEED | [论文前端](https://seed.bytedance.com/en/public_papers)的 US type 1 带 header 实测 2023 全切片 11 条、无续页，按北京 09-17 无标日；两地区 type 2 均空 | 受阻 | 仅技术博客同期公开档不可恢复，2025 近邻不能代表 2023 |
| SRC-BAIDU-ERNIE | [有效 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-16T16%3A00%3A00Z&until=2023-09-17T16%3A00%3A00Z)空、无续页，博客近邻 20250630092452 | 受阻 | 后来的有效项目不能代 2023 年机构来源 |
| SRC-XIAOMI-MIMO | [官方产品线](https://github.com/XiaomiMiMo/MiMo)始于 2025 | 不适用 | 不外推其他项目 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)窗口 nearest 20260601015052 | 受阻 | 旧站当期官方材料未恢复；现代技术博客不代旧档 |
| SRC-ARXIV | [同期公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)周六晚无公告；Availability 最近 [原榜](https://web.archive.org/web/20230916120922id_/https://arxiv.org/list/cs/new)显示 09-15 前批；本窗 DataCite 0 | 已检查 | 日期例外只接受同期官方公告或邮件 |
| SRC-LLAMA-CPP | [主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-16T16%3A00%3A00Z&until=2023-09-17T16%3A00%3A00Z)有效 7 条、无续页，跨时区过滤后 4 条 | 已检查 | #3231 已跨下一北京时间日，只作原版反证；非 release |

[本窗恢复与确版停点](../_sources/daily-20230918/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #2470](https://github.com/ggml-org/llama.cpp/pull/2470) | 2023-09-17 | 在多卡矩阵路径小批启用 peer access，改变数据到达路径且暴露逐方向 capability 检查；2 + 2 + 2 = 6，兼容与纠错深入 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY`，[Ch54 peer tier](../../../../books/part-05-inference-system/54-gpu-memory.md#peer-gpu-spare-memory-是可撤销的中间-cache-tier)已有拓扑与回退约束，本文保留版本反例，不补书 |

## 4. 证据与知识整合

### [llama.cpp #2470](https://github.com/ggml-org/llama.cpp/pull/2470)

[PR API](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2470)开帖 07-31，合入 09-17 14:37:54Z（北京 22:37:54）。[确版](https://github.com/ggml-org/llama.cpp/commit/111163e2463171891680feed94371eb9becd9817.patch)让 `ggml_cuda_op_mul_mat` 用这一批的 token 轴选择 peer 状态，默认阈值 128，实调用限非 debug 构建和包含主卡的不同设备对。原版调用 `cudaDeviceCanAccessPeer`，却没有以其返回的 capability 包裹开关；[后续 #3231](https://github.com/ggml-org/llama.cpp/commit/ee66942d7ef7c259528158f9a3bd1c314984d32f.patch)才加入检查，其 UTC 主线字段 09-17 21:35:20Z 已属北京 09-18，仅作反证。不能把日期外修复写成该版已支持任意设备拓扑。

作者表限 3 张 P40、多卡原 master 与 PR 的同模型对照。7B Q4_0、`tg128` 为 44.48 → 56.23 tok/s；同模型 PP 384.37 → 365.01 tok/s。13B/Q4_0 的 `tg128` 30.32 → 37.46，PP 243.87 → 224.95。原因不能只归结为分配慢，作者也未完成此归因。未复现实验，未作其他拓扑、版本、并发或 SLO 认证。

同一家族的 [#3220](https://github.com/ggml-org/llama.cpp/commit/578d8c8f5cb72f354bc115ba230ee5b2d803eee7.patch)在 scratch 分配前显式选回 main device；这是分配 owner 的纠错，不是 P2P 提速结果；[#3215](https://github.com/ggml-org/llama.cpp/commit/b541b4f0b1d4d9871c831e47cd5ff661039d6101.patch)只改变 Windows CI 各变体的 shared-library 构建开关，不保证已有发行包 ABI。Ch54 的[peer tier](../../../../books/part-05-inference-system/54-gpu-memory.md#peer-gpu-spare-memory-是可撤销的中间-cache-tier)已要求另核拓扑、远程指针、竞争与回退；这里证明的是旧 runtime 设备对访问许可，**不是**该章 peer cache placement 实现，也不建议照搬阈值。Ch42 的执行身份覆盖构建/制品边界。无 Books 写入。

## 5. 缺口与下一步

- 本窗终态保留项：[机构历史证据](../_sources/daily-20230918/DISCOVERY.md#实际近邻与重开)只在有当窗官方快照、作者发布或制品时重开 §2 相应行。不用于正面证据、Books 或无遗漏断言。arXiv 只因本窗官方临时公告或同期邮件重开对应分类；混元维持原暂停。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

复取 #2470 确版、合入时间和作者同硬件对照，核开关、主卡参与、未受 capability 保护的路径及 PP 退例。复取 #3231 后窗补丁，不提前采用；#3220 只确定 scratch 分配前的 device，#3215 的证据限 CI 构建。读 Ch54 的 peer 路径与回退条件及 Ch42 的制品身份，不把直接设备访问当作 peer HBM cache 或真实线上收益。来源抽查复取 09-15 的邻榜三栏、Seed 带 header 的 11 条无续页，并按 §2 区分可读分支、日期近邻与无法恢复的机构档。各限制按 §5 定点处理。

结论：通过
