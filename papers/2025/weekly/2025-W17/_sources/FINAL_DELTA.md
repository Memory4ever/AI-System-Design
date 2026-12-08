# W17 终验差额：两项作者审阅

仅收束主线指定的两项。重要修订和实现正确性变更均按受影响内容深入；本文件是作者回执，不是独立签字。未改 README、独立回执、Books 或 Daily，未重跑日报或重试被限流的 commits 查询。

## Prompt Depth Anything 2412.14015v2

**日期与去重。** [04-23 Daily 的来源](../../../04/_sources/daily-20250423/DISCOVERY.md)和[独立回执](../../../04/_sources/daily-20250423/INDEPENDENT.md)已实读[北京时间 04-23 官方 CS 榜回放](https://web.archive.org/web/20250423051714id_/https://arxiv.org/list/cs/new)，Replacement #508 明列 v2；04-22 的早榜和末档均未列。`2025-04-22T14:42:39Z` 是 [v2 版本史](https://arxiv.org/abs/2412.14015v2)提交时间，不是公告日。04-22 Seed 论文卡是 2024 年 12 月 [v1](https://arxiv.org/abs/2412.14015v1)同核，不是 v2 抢先公开；原回执排的是 04-22 窗，不冲突。本周只收 04-23 修订事件，沿用原家族身份，不再给分，不把 v1 再列一行。作者未重取榜页。

**实际差分。** 作者实际取得并对读 [v1 §3–5、表 1–3 与附录 C](https://arxiv.org/html/2412.14015v1)和 [v2 同处](https://arxiv.org/html/2412.14015v2)。两版保留同一多尺度稀疏 LiDAR→DPT、深度尺度归一、合成数据/伪深度流程和本模型表 1 的行；§3.3 仅补其他训练方法的参考句，不是实际采用或实现变化。作者解析段落和表项确认六个 Lotus 数值；主线另逐项比对两版各 97 个表项和图注，同样只见这一基线数值行改动。报告行原数如下，均为 ARKitScenes 表 1 的 zero-shot `Post.`（LiDAR 后对齐）列组，低者好：

| 分辨率 | Lotus v1 L1 / RMSE | Lotus v2 L1 / RMSE | `Ours_syn` L1 / RMSE（两版不变，网络融合） |
| --- | --- | --- | --- |
| 384×512 | 0.0853 / 0.1793 | 0.0624 / 0.0970 | 0.0161 / 0.0376 |
| 768×1024 | 0.1038 / 0.1782 | 0.0621 / 0.0962 | 0.0163 / 0.0371 |
| 1440×1920 | 0.1941 / 0.2741 | 0.0622 / 0.0965 | 0.0170 / 0.0376 |

**采用边界与反侧。** 仍低于 Lotus 的是该表中以 HyperSim 训练的 `Ours_syn`，不是把更强的非 zero-shot 模型拿来对比。例如最高一栏的 RMSE 比值（Lotus / `Ours_syn`）从约 7.29 收窄到 2.57；旧值还会误导读者以为 Lotus 随分辨率扩大显著变差，v2 三档近似持平。两种系统虽都借助稀疏深度，但 `Post.` 是在预测后以 RANSAC 拟合尺度和偏移，`Net.` 是模型内融合，不是控制其他因素只换架构的消融。修订没有解释为何 Lotus 数值变化；不猜重跑、修代码、换权重或更换评测。表 1 上限是 1440×1920 并有高功率 LiDAR 标注；§4.3 的 2160×3840 只是另一组 A100 运行展示，不能拿来补 4K 定量精度。保 §5 的远距离 iPhone LiDAR 噪声与时间闪烁；不外推任意传感器、3D 真值或端到端时延。未运行评测、未检查权重或代码。

**实际 Books 与报告落点。** `已有覆盖`：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已有绑定组件和评测运行身份、按相同协议配对并限制差值归因的规则，章首运行例明确不把整套配置差归给模型；只读核对未见需替换的 Lotus 或该论文数值。修订仅纠正家族局部基线，不增加表示/生成机制或书稿段。**§3** 写 `[2412.14015v2] | 2025-04-23 | ARKitScenes 表 1 Lotus 三档 baseline 修订，优势量级收窄；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM Ch66`。**§4** 写 v1→v2 与 `Ours_syn` 最大档的实例、`Post.`/`Net.` 不同及 4K 定量外推限制，连本回执和精确 v1/v2；不要把目录时钟当修订。

## DeepGEMM #90 indivisible TMA

**日期与事件。** 作者读[官方 PR #90](https://github.com/deepseek-ai/DeepGEMM/pull/90)合并事件尾项，`95e81b3dd6704e279e5f4757c5b94776ac988a8d` 合入 `main` 的同一 HTML `relative-time` 为 `2025-04-23T06:55:14Z`；[同一 squash commit 的 patch](https://github.com/deepseek-ai/DeepGEMM/commit/95e81b3dd6704e279e5f4757c5b94776ac988a8d.patch)头为 `Wed, 23 Apr 2025 14:55:14 +0800`，同定北京 04-23。PR 的 04-22 会话、其他 PR、稳定 tag 和下游 wheel 都不是此事件。原定时 API 403 仍是访问记录，具名公开合入与确版源码足以关此项。

**固定实现。** 作者读 [PR 差分](https://github.com/deepseek-ai/DeepGEMM/pull/90.diff)并回读合并 SHA：[`gemm.py` L41–44、L145–166](https://github.com/deepseek-ai/DeepGEMM/blob/95e81b3dd6704e279e5f4757c5b94776ac988a8d/deep_gemm/jit_kernels/gemm.py#L145-L166)、[`scheduler.cuh` L49–96、L112–143](https://github.com/deepseek-ai/DeepGEMM/blob/95e81b3dd6704e279e5f4757c5b94776ac988a8d/deep_gemm/include/deep_gemm/scheduler.cuh#L49-L143)、[`fp8_gemm.cuh` L194–223、L277–284](https://github.com/deepseek-ai/DeepGEMM/blob/95e81b3dd6704e279e5f4757c5b94776ac988a8d/deep_gemm/include/deep_gemm/fp8_gemm.cuh#L194-L223)与 [`tma_utils.cuh` L83–91](https://github.com/deepseek-ai/DeepGEMM/blob/95e81b3dd6704e279e5f4757c5b94776ac988a8d/deep_gemm/include/deep_gemm/tma_utils.cuh#L83-L91)。正常与 grouped contiguous 的选参不再以目标维长度对 `block_dim × 2` 整除为双播资格的统一硬门；scheduler 对启用双播时的奇数块组切成可配对的偶数部分与单块尾组（例如 5→4+1；A 广播沿 N tile 配对，B 沿 M）。单块尾或 grouped contiguous 的 B 两个 tile 不属同 group 时，运行时 multicast count 取 1，分派到普通 `SM90_TMA_LOAD_2D`，不是整算子退出 TMA；A 与 A 的 scale 共用一项判定，B 有自己的判定。无有效 peer 时 empty-barrier arrival 改投本 CTA，与是否共享同一 operand 的检查分开。

**限制和回退。** 固定 JIT 路径仍只选单播或双播，双播受 `m >= 512` 的配置启发及 SM 数可被 2 整除约束；grouped masked 没有得到同样的放宽，仍只允许 A multicast 且要求 N tile 数 `ceil_div(n, block_n)` 为偶数。尾组单播重复部分读，是否值得还受调度、barrier 和实际访存影响，代码不是速度证明。只证固定 SM90 FP8 kernel 的这条分支，不外推任意 M/N/K、Blackwell、完整支持矩阵、驱动兼容、稳定发行或净速；未编译、未跑 GPU，也不拿 PR 页后来提及的测试当 2025 同期结果。

**实际 Books 与报告落点。** `已有覆盖`：主 owner `INFER-TENSORRT-LLM` [Ch49 TMA 搬运与流水](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#tma-解决搬运不负责矩阵计算)已经把 tile movement 与 GEMM、发布/复用 barrier 分责，跨 block 小节已经要求校验 peer 生命周期并以同 shape 非 cluster 路径对照，[专用 DeepGEMM 段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#deepgemm-是专用分支不是-cublas-的线性替代)也明确 grouped 不自动消除 tail tiles。辅助 [Ch54 memory hierarchy](../../../../../books/part-05-inference-system/54-gpu-memory.md#从-memory-hierarchy-开始)已有物理字节过哪段、谁共享以及实际可持续带宽的判断，并把执行侧交 Ch49；不迁移 scheduler 或把此 PR 写成显存容量改变。固定双播/尾块是已有原则的版本例，不增加 Books。**§3** 写 `[#90] | 2025-04-23 | SM90 FP8 普通/连续 grouped GEMM 的奇数 tile 尾组改普通 TMA，成对任务保留条件双播；2+2+2=6 | 深入完成（实现正确性） | 已有覆盖：INFER-TENSORRT-LLM Ch49；Ch54 为实际搬运与共享边界`。若同家族已列，只补 #90 事件，不额外计家族。**§4** 给固定 SHA，分开尾组/不同组回退与 peer barrier；同段保 masked A/偶数 N tile、架构和未验证收益的限制，不写成 release。
