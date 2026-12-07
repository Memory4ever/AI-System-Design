# Daily Research — 2024-02-11

**规范：** V3
**窗口：** 2024-02-10 ～ 2024-02-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:32:51+08:00

## 1. 结论

1 个候选家族完成深入取证并通过独立复核。llama.cpp 在 Metal 图执行例程加局部对象池；同日 CPU 取消接口是下游同步，Vulkan 限并发只发生在 shader 构建期。没有 Books 改动，也未运行历史构建或复现实验。周六回放仍是前一日 CS 榜，DataCite 当窗无 arXiv 登记；历史机构目录的实际限制见 §5，不由此推所有发布为零。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,441 有效日期按本窗 0；[02-18 Research](https://web.archive.org/web/20240218053257id_/https://openai.com/research)回放可读，近窗 02-08/14 原件传输失败 | 受阻 | 日窗 Research 精确回放缺，RSS 与晚近目录不替代该档 |
| SRC-ANTHROPIC | 本窗 [02-10 Research 回放](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)实读，最新可辨 01-14；[Alignment archive](https://alignment.anthropic.com/)及 [02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)对子集相容 | 已检查 | 限实际可见研究和新闻目录 |
| SRC-GOOGLE-AI | [DeepMind publications 第 6 页](https://deepmind.google/research/publications/page/6/)由 02-11 与 02-08 夹定；[Google 02 月博客](https://research.google/blog/2024/02/)邻 02-06/13 | 受阻 | Google Research 非博客论文的日级切片未恢复 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及 Blog 第 14/15 页混排；02-06 标注公告、02-21 水印研究页为邻接证据 | 受阻 | FAIR 当窗日级目录 |
| SRC-QWEN | [旧 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)内 02-04 与 03-28 夹定，止于第 9 页从 01-23 向前 | 已检查 | 无，限指定博客切片 |
| SRC-DEEPSEEK | DeepSeekMath v1/v2 在本窗之前已提交；主线历史限界取得三个邻接窗提交，无当窗事件 | 受阻 | 项目历史切片已核；官网本日目录未恢复 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)无 2024 条目；官方项目目录与 Mooncake v1 定点核窗外 | 受阻 | 早期官网本日技术目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户明确恢复时重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、发布说明与 ChatGLM3 当窗主线；项目 API 首个空结果 | 受阻 | 早期 Research 本日切片 |
| SRC-BYTEDANCE-SEED | [2024 Publications 原筛选](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)以公开 US locale 读到 47/52 项，实际可见部分本窗没有条目 | 受阻 | 未返回论文与博客不可猜测为零 |
| SRC-BAIDU-ERNIE | 现技术博客转产品页，官方项目仓指 ERNIE 4.5；[千帆 2024 年 2 月变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)邻 02-05/27 无本窗更新 | 受阻 | 仍缺官方旧技术目录，产品表单独核过 |
| SRC-XIAOMI-MIMO | [公司公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首个 MiMo 开源推理模型 2025-04 发布 | 不适用 | 仅指定技术线 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog)及中文、Agent 博客未至本窗；官方招股书将 abab6 列于 1 月 | 受阻 | 月级里程碑不替代历史技术目录 |
| SRC-ARXIV | 周六回放两捕获均为 Fri 02-09，首尾 1–642；当窗 DataCite 0，前窗阳性对照 826；[原件锚点与统计](../_sources/daily-20240211/DISCOVERY.md#续跑源窗与证据) | 已检查 | 限常规 CS 批次与 arXiv 登记；不代其他渠道 |
| SRC-LLAMA-CPP | [主线历史](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-09&until=2024-02-11)经 API 复算当窗 5 个提交，核关键 PR 合入及精确补丁 | 已检查 | 无来源缺口；不存在独立试跑证明 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp Metal graph compute autorelease fix #5437](https://github.com/ggml-org/llama.cpp/pull/5437) | 2024-02-10 | 推理图重复执行会积累临时引用的报告，推动把 Metal host 清理绑定到单次图执行而非外层调用寿命；2 + 1 + 2 = 5 | 深入完成 | 仅报告：后端局部修补，未建立通用设备内存或取消设计的新条件 |

## 4. 证据与知识整合

### [llama.cpp Metal graph compute autorelease fix #5437](https://github.com/ggml-org/llama.cpp/pull/5437)

分数对应局部后端机制，本项因实际正确性修复深入取证。[精确补丁 f026f81](https://github.com/ggml-org/llama.cpp/commit/f026f8120f97090d34a52b3dc023c82e0ede3f7d.patch)只有 `ggml-metal.m` 两处插入，给 `ggml_metal_graph_compute` 加一层 `@autoreleasepool`；返回前退出局部 pool，不变更图调度、tensor allocator 或请求回收。[报告者的 M1 观察](https://github.com/ggml-org/llama.cpp/issues/5436)是连续推理出现进程内存增长、修改后千次请求用量稳定，未公开模型、精度、长度、batch、并发、内存曲线或受控对照。可核的是作用域变化，不能从现象定位全部保留对象或推导 GPU 显存和性能保证。

另一个独立的 CPU 变更 [4633d93](https://github.com/ggml-org/llama.cpp/commit/4633d93af08d890ecd00fa6e4f61d76f21cded4c.patch) 是 ggml #725 的下游同步，与 Metal #5437 不同家族。它把 callback/datum 从 context 传到 cached plan 与 immediate compute；生成过的 plan 不会随 setter 自动变更。上游于前窗合入，不重复算机制首发。[Vulkan #5427](https://github.com/ggml-org/llama.cpp/pull/5427)的 semaphore 只约束 SPIR-V 生成任务，不改运行期图内并行。两项不另入选，详见[提交表](../_sources/daily-20240211/DISCOVERY.md#按需触发llamacpp)。

Books 对照：[Ch42 请求状态机](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机)（`INFER-REQUEST-LIFECYCLE`）已经区分发出取消、执行停止和确认释放，CPU setter 没有新增回收协议；[Ch54 固定、动态与瞬时占用](../../../../books/part-05-inference-system/54-gpu-memory.md#固定动态与瞬时占用)（`INFER-GPU-MEMORY`）讨论 GPU 工作区与常驻容量，不能将 host pool 补丁当作其通用变更。精确版本的修复留在本报告。

## 5. 缺口与下一步

本窗终态保留项：§2 各标记受阻的机构仍缺 02-10 日级目录、Seed 未恢复的实际实体或带日期的具名原件；现行入口、同期邻接正本和切片的停止位置分别见[来源](../_sources/daily-20240211/DISCOVERY.md#续跑机构实际入口与停止边界)与[独立复核](../_sources/daily-20240211/INDEPENDENT.md)。取得同一来源可定日的目录、快照或具名一手正文才定点重开对应行与受影响候选；这些缺口不用于正面证据、Books 或无遗漏断言。腾讯混元只按用户明确恢复后重开。

## 6. 复核

复核者：主协调者（非本日报作者）

结论：通过

[独立回执](../_sources/daily-20240211/INDEPENDENT.md)核原榜、14 个每日来源及 1 个按需入口、1 个候选与 4 个排除，明确 Metal、CPU 取消和 Vulkan 构建各自的边界；补被遗漏的机构目录切片。不将非候选或未知档案算进 Books，不把静态代码阅读当运行结果。V3 结构与一致性校验通过。
