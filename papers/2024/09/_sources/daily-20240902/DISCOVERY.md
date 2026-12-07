# 2024-09-01 来源与首公开核对

## arXiv

北京时间 2024-09-01 对应美东夏令时 08-31 周六 12:00 至 09-01 周日 12:00。按 [2024-08-28 生效的官方日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，窗内唯一 20:00 槽在周六，无常规公告。周日 20:00 落在下一北京时间日。另核到 [2024 年 Labor Day 官方通知](https://blog.arxiv.org/2024/08/29/attention-authors-temporary-changes-to-announcement-schedule-due-to-labor-day-holiday/) 所取消的是美东周一 20:00。

| 核查入口 | 结果 | 原响应 SHA-256 |
| --- | --- | --- |
| [09-01 捕获的 `cs/new`](https://web.archive.org/web/20240901073824id_/https://arxiv.org/list/cs/new) | 内页 08-30，333 New / 55 Cross / 198 Replacement，1358450 字节。 | `e9d0fbed89ea3aed2540395452a0379e45620fcbf80d8d70c27da46aa33f83b5` |
| [09-02 捕获的 `cs/new`](https://web.archive.org/web/20240902072750id_/https://arxiv.org/list/cs/new) | 内页 09-02，288 / 40 / 205，1555556 字节。 | `7d519791b1db1de0e9ea72fa400a4821bc5a231a1c424d44734e9a0fb152a0f5` |
| [本窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-08-31T16%3A00%3A00Z+TO+2024-09-01T16%3A00%3A00Z%7D&page%5Bsize%5D=5) | 200，`total=0`。查询为登记 UTC 左闭右开区间，页长 5。 | `4406bb5ff3dc293d1ec6cc590a2d29ba67b9cbdd0601d688c09b3e611d2dd09a` |
| [下一自然日 DataCite 正控](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-01T16%3A00%3A00Z+TO+2024-09-02T16%3A00%3A00Z%7D&page%5Bsize%5D=5) | 200，`total=681`。首五条为 `2408.17063`、`2408.16917`、`2408.16852`、`2408.17250`、`2408.16801`，登记时间在 09-02 01:29～01:40 UTC。 | `956070c41209556fc57f2d1864ed69be1a28f75835ae15b467d624748288a96e` |

只用列表标题和分栏边界，不把相邻的全部论文当成 09-01 补检队列。登记对照不涵盖独立作者稿、非 arXiv 发布或异步管理活动。按语言模型、训练优化、推理/编译/体系结构、工具代理、多模态与检索主题的具名补检中，发现以下易错归属：

- [Nanhu-vdot，2409.00661v1](https://arxiv.org/abs/2409.00661v1)。v1 提交于 09-01 08:27 UTC。[DataCite 原登记](https://api.datacite.org/dois/10.48550/arXiv.2409.00661)是 `arxiv.content` 的 `findable` 条目，`registered=2024-09-04T04:17:04.000Z`。补得 [09-04 原榜第 313 条](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item313)，确认 09-04 北京时间常规公告归属。精确日期来自榜单及日程，DOI 登记只作交叉证据。

## 定点发布工件

| 材料 | 实际时间与原件 | 初筛处置 |
| --- | --- | --- |
| CogVideoX 量化示例 | [固定 patch](https://github.com/zai-org/CogVideo/commit/24ea0e9417a11f45242f33ecab5e7d47cce66d14.patch)的对象日期是 09-01 18:28:54 +0800，915 字节，SHA-256 `a70406ca0715e0361dab903f5ae7ca8fb2585b2da51ecd87f24344b03065164a`，实际公开由当窗推送证明。[同一分支另一提交](https://github.com/zai-org/CogVideo/commit/0f3c08628c339c9d555d484c50cdeb431f4ce158)只改项目链接和清理 import。 | 前者实际改示例的默认卸载调用，日期确认后入报告。后者按贡献关闭。 |
| MiniMind-V1 108M | [08-31 23:19 BJT 的 commit 所指 README](https://raw.githubusercontent.com/jingyaogong/minimind/90e8601c30/README.md)已载模型更新并标 09-01，[09-01 当天 README](https://raw.githubusercontent.com/jingyaogong/minimind/7e9621fe00908965438d58c02b89d836f9878d3f/README.md)保留同一描述。commit 时间不证明当时已公开。[GitHub Release](https://github.com/jingyaogong/minimind/releases/tag/minimind-v1)的 published_at 是 09-02T05:17:07Z，为另一个工件角色。 | 私有分词器与训练轮次共同变动，原稿主观分数和 C-Eval 示例未隔离这些因素。无长期机制或可归因证据，关闭。 |
| Graphcore 论文月评 | [作者原月评](https://graphcore-research.github.io/2024-09-01-potm/)标 09-01，所述 Spectra、测试时计算和知识图谱实验链接均为各作者之前公开的论文。读三节方法、结果及 takeaways，图示用于解释原结果。 | 原综述是本日发布，文中实验是各论文自己的证据，未给新对照或改变判断的可核结论。 |
| ViewCrafter 单视角 | [09-01 作者固定 README](https://raw.githubusercontent.com/Drexubery/ViewCrafter/950bbbe54f6623a646527ff7411cec86ac59fadf/README.md)明列同日对外发布项目页、单视角权重和代码，目标 commit 对象时间 09-01 21:29:04 +0800；该时刻不等推送时刻。[精确代码](https://github.com/Drexubery/ViewCrafter/blob/950bbbe54f6623a646527ff7411cec86ac59fadf/viewcrafter.py)与 09-04 榜单 [New #921](https://web.archive.org/web/20240904042015id_/https://arxiv.org/list/cs/new#item921)同核。 | 只采用当日可核的单视角工件。08-29 权重存储时间不改作者发布日。作者记有早期预印本更新，但完整旧件未恢复，09-04 原文的指标和单独实验只按后到证据。 |

CogVideoX 的 patch 移除了 `enable_sequential_cpu_offload()` 的实调用。[精确代码](https://github.com/zai-org/CogVideo/blob/24ea0e9417a11f45242f33ecab5e7d47cce66d14/inference/cli_demo_quantization.py#L64-L95)保留 `enable_model_cpu_offload()` 和 VAE slicing、tiling，且没有按 FP8、INT8 自动选路。[同期 Diffusers v0.30.2 文档](https://huggingface.co/docs/diffusers/v0.30.2/en/optimization/memory#model-offloading)仅说明两种卸载粒度。新旧显存、兼容性和运行性能没有独立测量。

日期先用公开事件查询定位两时点，该投影没有精确 SHA。随后从[原小时档](https://data.gharchive.org/2024-09-01-10.json.gz)取 HTTP 206 连续字节 `0–39999999`，长度 40,000,000，SHA-256 `60645f46233dc85a05a5c4c70f6210a764aca79a1ec6b2cb2821dce59bcb58ed`，解到 10:35:25Z。取以下两个 GitHub 事件（均为 `public:true`、`THUDM/CogVideo`、`refs/heads/CogVideoX_dev`、`PushEvent`）。逐行 SHA-256 含换行。

| 事件 | `created_at` | `payload.head`，与唯一 commit SHA 一致 | 原 JSON 行 SHA-256 |
| --- | --- | --- | --- |
| `41522212319` | 2024-09-01T10:23:23Z | `0f3c08628c339c9d555d484c50cdeb431f4ce158` | `8326f4d281bd9576bcd8efa58efd8947b6ef137a90bd172f6a427a5b16c64ee1` |
| `41522274850` | 2024-09-01T10:29:01Z | `24ea0e9417a11f45242f33ecab5e7d47cce66d14` | `407bc3750118de57f1d77b82367b160a8ecdd8be38572cf9bbef47dea93b5b0e` |

[PR #224](https://github.com/zai-org/CogVideo/pull/224#event-14096655544)和[原 patch](https://github.com/zai-org/CogVideo/pull/224.patch)确认两条提交随 `dcb82ae30b454ab898aeced0633172d75dbd55b8` 于下一北京时间日进入 main，同一改动未重新计入候选。
