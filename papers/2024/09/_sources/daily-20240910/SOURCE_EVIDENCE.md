# 2024-09-10 原始筛选与定位

报告 [2024-09-10](../../10/README.md)，公开窗为北京时间 2024-09-09，UTC 半开窗为 2024-09-08T16:00:00Z ≤ t < 2024-09-09T16:00:00Z。

## arXiv 当期原榜

- 2024 当时有效的 [公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)为周日 20:00 Eastern 的 Monday 批，实际为 2024-09-09 08:00 北京时间。[08:00:39Z 捕获](https://web.archive.org/web/20240909080039id_/https://arxiv.org/list/cs/new)和 [11:12:15Z 捕获](https://web.archive.org/web/20240909111215id_/https://arxiv.org/list/cs/new) 的文件各 1,473,487 字节，SHA-256 同为 67b1b627a05728fdefadc32300e9b194dbfe711fc6c15768b34aafeca241e2e0，页内标题 Mon, 9 Sep 2024。回放时间只证已可见。
- 页内显示 New 到 #261，Cross 从 #262 到 #298，Replacement 从 #299 到 #496。按各栏位置、原 abs 锚、各自精确版本和题名筛选，原榜为 CS 聚合，不把这批说成 arXiv 全学科。N30 NESTful 和 N34 XCoder 虽然较早提交，不出现在 [09-06 正栏与跨投](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new)，由 09-09 原榜定本次 arXiv 角色。R414、R457 有后续版本，核当日所指当版，未用今日默认正文代替。
- [DataCite 注册切片](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-08T16%3A00%3A00Z+TO+2024-09-09T16%3A00%3A00Z%7D&page%5Bsize%5D=8)原响应 total 684、86 页、第一页实读 8 个，次窗 total 947、119 页、第一页 8 个。它只用于确认注册日与公告时点可不同，项目候选由原榜入窗，未把注册数或未遍历的页当作筛选计数。
- 标题、摘要和通用分类完成初筛。相关程度和明确纠错、修订、负面证据或安全信号分别处理。入选正文链接在主报告；下列是普通排除的代表、重点修订比对和源停点。范围外的生医/自然科学与攻击并未读取为可采用机制。

## 正本材料指针

| 原榜位置或事件 | arXiv 家族／提交角色 | 原件取到的版本 |
| --- | --- | --- |
| 原榜 New 30 | [2409.03797v1](https://arxiv.org/html/2409.03797v1) | HTTP 200，196,667 B，SHA-256 d261b7ab866af2eaa62eca2aa6ad28f1c077c40c87293a397de3c9406119418c。 |
| 原榜 New 34 | [2409.03810v1](https://arxiv.org/html/2409.03810v1) | HTTP 200，218,718 B，SHA-256 8f15186ea34daa831897efc693abf5ccb628569b2804f06f37cf2a658b9ccaa3。 |
| 原榜 New 45 | [2409.03856v1](https://arxiv.org/html/2409.03856v1) | HTTP 200，500,246 B，SHA-256 b876c2608ce0ff3c379c37fdc2be0cba6d12bbac89ffa94b1edc09d766b2f7c8。 |
| 原榜 New 93 | [2409.03953v1](https://arxiv.org/html/2409.03953v1) | HTTP 200，310,082 B，SHA-256 d3853f0ea07ec1ceb16f6f7e1686bb5b2b06b4c1fd6e3cfba93299f934f845c5。 |
| 原榜 New 105 | [2409.03992v1](https://arxiv.org/html/2409.03992v1) | HTTP 200，68,809 B，SHA-256 0c15d4c5b90a7977903736b5e2bf2560430b6a8a82a6b3b45224409cda096677。 |
| 原榜 New 106 | [2409.03996v1](https://arxiv.org/html/2409.03996v1) | HTTP 200，269,145 B，SHA-256 d16097e096f5593cf8853eeb4e3a4341edb608a16bb597a89bd4594d6d94a6a8。 |
| 原榜 New 112 | [2409.04005v1](https://arxiv.org/html/2409.04005v1) | HTTP 200，109,930 B，SHA-256 1480483b3682d7c7aeadb22f11b195cd6a37d832d989505b4e8fbe9dcd2a02dc。 |
| 原榜 New 118 | [2409.04016v1](https://arxiv.org/html/2409.04016v1) | HTTP 200，133,783 B，SHA-256 fac762f6f7a9f3ab81c5d6b393b71b445bb152cbf591836f05475c5c370db8df。 |
| 原榜 New 126 | [2409.04041v1](https://arxiv.org/html/2409.04041v1) | HTTP 200，137,369 B，SHA-256 942d988394a1e3d32a8300c0a77cd0f5218477e71d9eef3c070f7867db22ce7e。 |
| 原榜 New 129 | [2409.04053v1](https://arxiv.org/html/2409.04053v1) | HTTP 200，296,355 B，SHA-256 cc648ecd441c63f07e81c50995eb1c9e56da60bab713aa7b8b321bcc00058dab。 |
| 原榜 New 153 | [2409.04109v1](https://arxiv.org/html/2409.04109v1) | HTTP 200，1,012,544 B，SHA-256 16bb07454b4c9b6ea07dc7db52e5425721fafe8a86a9b875a4a121956d334499。 |
| 原榜 New 170 | [2409.04168v1](https://arxiv.org/html/2409.04168v1) | HTTP 200，312,079 B，SHA-256 10cc196726a32d9519272e5ea48ade14d6c1d59a14f15cbec47ac6f4034778f0。 |
| 原榜 New 177 | [2409.04183v1](https://arxiv.org/html/2409.04183v1) | HTTP 200，188,734 B，SHA-256 a36e9460c832ad47139e9b40e2a68e4e686271264edfb417705fb38152f854cd。 |
| 原榜 New 180 | [2409.04188v1](https://arxiv.org/html/2409.04188v1) | HTTP 200，279,649 B，SHA-256 f53f3274856ccfbd7e472891b4bc02574f37f5d44a4e7c871c65a1e8832dda95。 |
| 原榜 New 187 | [2409.04206v1](https://arxiv.org/html/2409.04206v1) | HTTP 200，112,155 B，SHA-256 83358c551fc8b0d8de92595d4986771dd982be97039b528b50860b8a363b69f0。 |
| 原榜 New 221 | [2409.04318v1](https://arxiv.org/html/2409.04318v1) | HTTP 200，183,585 B，SHA-256 c8726288225594e599827ac67d2e57d31fcac2cef213df145d577f43577daa65。 |
| 原榜 New 251 | [2409.04410v1](https://arxiv.org/html/2409.04410v1) | HTTP 200，203,666 B，SHA-256 36d15efc6da1c3db1701686e9111021d8f6561fead45a9d57e8293e62338c8a0。 |
| 原榜 New 257 | [2409.04429v1](https://arxiv.org/html/2409.04429v1) | HTTP 200，275,357 B，SHA-256 1d4fe14121b4683e92ba0eba38df86f1e9048b407318036549ddbe2c3cd9877e。 |
| 原榜 New 258 | [2409.04431v1](https://arxiv.org/html/2409.04431v1) | HTTP 200，1,181,096 B，SHA-256 5eb7f56813e62fabe840ddc133faa8940a4bb14530797d3f5fb1e81ecf3b71c6。 |
| 原榜 New 260 | [2409.04434v1](https://arxiv.org/html/2409.04434v1) | HTTP 200，433,141 B，SHA-256 4709e95da43c94be2736f69ff2e154b39392f5e5ba77811e278b8dc1b5e06905。 |
| 原榜 Replacement 349 | [2402.03666v3](https://arxiv.org/html/2402.03666v3) | HTTP 200，268,332 B，SHA-256 a7da3dbd48d553a0992f28c4bf884c100f4e3d686f24835641efce55dab2be53。 |
| 原榜 Replacement 364 | [2403.08108v2](https://arxiv.org/html/2403.08108v2) | HTTP 200，201,229 B，SHA-256 0effc4cdbe4f5d10d6fef570207afed55c1c93db7d37b6571b9193622737aff5。 |
| 原榜 Replacement 380 | [2405.03486v2](https://arxiv.org/html/2405.03486v2) | HTTP 200，387,342 B，SHA-256 2f3452a66a657df0b067b929d88053d1713bd3e5448d11629866d0cc35e32abb。 |
| 原榜 Replacement 393 | [2406.04888v2](https://arxiv.org/html/2406.04888v2) | HTTP 200，147,835 B，SHA-256 8c635207054757919cbee39da0349e8c39a350e0442caa19ed9fdf5cd60caca9。 |
| 原榜 Replacement 394 | [2406.05572v2](https://arxiv.org/html/2406.05572v2) | HTTP 200，698,993 B，SHA-256 272adf987071b5105b2491e67f38d29b76f46e71458fb8c7878f4bc855ff0a88。 |
| 原榜 Replacement 397 | [2406.10126v2](https://arxiv.org/html/2406.10126v2) | HTTP 200，179,246 B，SHA-256 47ee40c021f1199b24a4a06050b365f8f582abc7f2cc4f3d5127944339e4a84c。 |
| 21:43:11 主干合入 | [#254 时间线](https://github.com/zai-org/CogVideo/pull/254#event-14183726814) | 09-09 13:43:11Z 合 main，f47370a60126daff0e6cf23005eff96034c8f6a6。[原 4 提交 patch](https://github.com/zai-org/CogVideo/pull/254.patch) 3,516 B。 |

## Replacement 精确比对

采用前版及当日版的 HTML 正文、图表题和可读表内容。进一步调查只在实质变化需要时做。R349、R364、R380、R393、R394、R397 的确切增量和未采用推断已在报告 §4。上下版本表只有本窗相关项目例，不把 198 篇替换都当逐篇深审队列。

| 原榜 | 精确前版与当版 | 作者处置及依据 |
| --- | --- | --- |
| R333 | [v1](https://arxiv.org/html/2311.04939v1) → [v2](https://arxiv.org/html/2311.04939v2) | LooGLE 方法、短长依赖、正文实验与附录比较未见新的条件或数据。文本归一少量差别，不将替换号视为新证据。 |
| R337 | [v2](https://arxiv.org/html/2312.01397v2) → [v3](https://arxiv.org/html/2312.01397v3) | 提取正文同为 110 段，量化/剪枝方法与结果没有差额，未作新评分。 |
| R338 | [v1](https://arxiv.org/html/2312.02432v1) → [v2](https://arxiv.org/html/2312.02432v2) | 图文扩散模块适配同核，正文主差为致谢加入 demo 贡献。没有可归因的新设计或对照。 |
| R351 | [v1](https://arxiv.org/html/2402.05399v1) → [v2](https://arxiv.org/html/2402.05399v2) | CURE 的导航候选先缩小参数搜索面、后做带约束优化仍是两阶段。新稿改排导航/手臂结果和对照表述，较早稿已分别有模拟、设备、跨设置迁移与失败，未把项目贡献重计。证据只支持这些普通台架。 |
| R356 | [v2](https://arxiv.org/html/2402.16565v2) → [v3](https://arxiv.org/html/2402.16565v3) | 新增 URM 声明、重编号致谢，优化器排序结论不变。 |
| R363 | [v1](https://arxiv.org/html/2403.07747v1) → [v2](https://arxiv.org/html/2403.07747v2) | FineMath 提取正文不变，未见评测人口、分项或打分改变。 |
| R371 | [v2](https://arxiv.org/html/2404.04298v2) → [v3](https://arxiv.org/html/2404.04298v3) | SELF-[IN]CORRECT Table 2 题注有改，DG-Diff 定义、方法、泄漏和反向结果没有新依据。 |
| R396 | [v2](https://arxiv.org/html/2406.09246v2) → [v3](https://arxiv.org/html/2406.09246v3) | OpenVLA 主文 221 段提取一致，早前动作模型和微调角色保留，不能用页眉版本认新动作证据。 |
| R406 | [v3](https://arxiv.org/html/2407.03637v3) → [v4](https://arxiv.org/html/2407.03637v4) | QET §3.3 新增原始矩阵误差推导细节，同核旧版已尝试提出高斯情形的误差比，表述仍限独立、正态与未优化构造。对真实权重／KV 的误差及此比值可迁移性证据不足，未证 LLM 任务质量、低比特运行与总尺寸同条件，故不将新推导或压缩图当通过的系统变化。 |
| R410 | [v1](https://arxiv.org/html/2407.09050v1) → [v2](https://arxiv.org/html/2407.09050v2) | 只定位防御结果 §6。把早稿两张防御图汇到一图，所测正常任务准确度与误拒权衡仍应并记。新稿非防御实验不作采用，现无新防护保证或通用输入补救证据。 |
| R414 | [v1](https://arxiv.org/html/2407.11633v1) → [v2](https://arxiv.org/html/2407.11633v2) | DiT-MoE Fig. 4 分面/平衡损失的描述更细，v1 已有共享专家、专家数和同活跃参数的对照。所见不支持新容量或新采样协议。后续 v3 未用于当天结论。 |
| R428 | [v1](https://arxiv.org/html/2408.07482v1) → [v2](https://arxiv.org/html/2408.07482v2) | Training Overhead Ratio 正文提取 36 段相同，未见故障、恢复人口或指标口径变化。 |
| R430 | [v1](https://arxiv.org/html/2408.08651v1) → [v2](https://arxiv.org/html/2408.08651v2) | 反事实提示的受测设计和图表无新实质差额，归同族。 |
| R443 | [v1](https://arxiv.org/html/2408.16966v1) → [v2](https://arxiv.org/html/2408.16966v2) | UserSumBench 正文提取一致，未引入可采用的人口或隐私结论。 |
| R447 | [v1](https://arxiv.org/html/2409.00342v1) → [v2](https://arxiv.org/html/2409.00342v2) | AdaNAT 改 App A.3 局部训练细节表述，主文策略目标、计算取舍和实验设置未得到新的独立结果。 |
| R449 | [v1](https://arxiv.org/html/2409.01345v1) → [v2](https://arxiv.org/html/2409.01345v2) | PREP 只有极小文本差额，无新查询源、模型控制或复现消融，沿同族关闭。 |
| R455 | [v1](https://arxiv.org/html/2409.02834v1) → [v2](https://arxiv.org/html/2409.02834v2) | CMM-Math 正文无差额，未证新题集或评估模式。 |
| R457 | [v1](https://arxiv.org/html/2409.02919v1) → [v2](https://arxiv.org/html/2409.02919v2) | HiPrompt 加高分辨率推理相关工作，方法与表不变。v3 次轮，不合并。 |
| R463 | [v1](https://arxiv.org/html/2409.03381v1) → [v2](https://arxiv.org/html/2409.03381v2) | CogniDual 正文提取同为 41 段，闭合同核。 |

## 其他位置与排除

| 来源或位置 | 处置 |
| --- | --- |
| N2 VERA、N78 RETAIN、N79 Dataset Distillation | VERA 组合评价指标，RETAIN 是比较/记录已有回归切片的界面。N79 §§4–5 的小图像比赛以各自采样、UViT 扩散任务和生成质量侧为主，未给新设计变量的足够控制。 |
| N47 [MLIR Transform Dialect](https://arxiv.org/html/2409.03864v1) | 位置确证 arXiv 论文事件，底层 [LLVM Transform dialect](https://mlir.llvm.org/docs/Dialects/Transform/) 的 reusable schedules 和变换句柄已公开。v1 §§3–4 是通用 IR 变换、多案例组合的论文解释，早实现不重计。所见不直接证特定 AI 执行路径的复用与性能变化，v2 次轮提交不倒放。 |
| N40 角色标签、N229 分组语言 | 受测文本人口的合成角色或年龄切片及提示差异，仅限该评价范围，未给新增系统约束或可独立迁移证据。 |
| N97 机器人复位、N138 实体匹配、N211 AttentionX | N97 是局部台架任务和复位条件证据，未证多环境闭环。N138 是多个匹配表中部署既有模型的条件性效应，未证具体通用身份规则。AttentionX 的小 ViT 与 nano-GPT2 是有限对照，未分离共识类比与更新改式的通用增益。 |
| N125 及同类安全条目 | 只做身份和防护议题判断。N125 的隔离/缓解不足支持通用安全机制采用，攻击或绕过不做实验复现或引进。 |
| Cross C263／C264／C265／C287／C289／C292／C294／C298 | 临床、生命科学和组织域特定实务。标题、摘要及分类筛后结束，未用作项目工程增量。 |
| Cross C266 .03801／C268 .03805／C273 .03892／C290 .04140／C297 .04406 | OOD 量尺、数据准备界面、数值降阶、encoder-free VAE 及量子核基准各有限。C290 按直接优化 latent 替代显式 encoder 的标题摘要筛，尚未给足大模型目标、预算与消费接口的可迁移新证。Cross 角色自身不证明首次成果。 |
| R372 .09932 Foundational Challenges | [v1](https://arxiv.org/html/2404.09932v1)→[v2](https://arxiv.org/html/2404.09932v2)新增 §2.1.3 关于上下文可能指定哪些行为的研究问题，§3.3 的评价边界已在早稿；议题组织没有新模型、干预与对照，关闭为同族研究议程。 |
| R388 .20234、R436 .12787 | 以披露、风险/数据评估为主要贡献，记录原榜身份，无可采用的新独立防御证据。 |

## 定点机构与日期

- [CogVideo #254](https://github.com/zai-org/CogVideo/pull/254)页面嵌入 createdTime 2024-09-08T09:12:56Z，mergedTime 2024-09-09T13:43:11Z，baseSha 98466e674c873867967ad7fcb4e27242aea8e5c6，4 commits。[main merge 时间线](https://github.com/zai-org/CogVideo/pull/254#event-14183726814)和[原 patch](https://github.com/zai-org/CogVideo/pull/254.patch)给独立角色。202484e77f5b3b271484fd6dafc7ee0952ac29c4 是早一天 padding 修正，41990b0228c1ba158c396a3b65dafaa6aa24983f 的输入色序更改随该 merge 确证。README 报精度问题又撤销不能当跨设备实测。
- CogVideo [合并点依赖](https://raw.githubusercontent.com/zai-org/CogVideo/f47370a60126daff0e6cf23005eff96034c8f6a6/inference/gradio_composite_demo/requirements.txt)允许 scikit-video 1.1.11。[该历史 wheel 的 PyPI 元数据](https://pypi.org/pypi/scikit-video/1.1.11/json)给 SHA-256 4fc131e509aaeeb0eecb6acb58b92a7ef905be5dbe27ed1d1ae089634b601f23，下载一致。wheel 的 skvideo/io/io.py L180、251 默认以 FFmpegReader 调用，skvideo/io/abstract.py L177 对未指定输出 pix_fmt 设置 rgb24。[主干实际函数](https://raw.githubusercontent.com/zai-org/CogVideo/f47370a60126daff0e6cf23005eff96034c8f6a6/inference/gradio_composite_demo/rife_model.py) L101–108 只从 cv2 取帧计数，未对 skvideo 指定通道。该受支持路径红蓝确实互换，不能由注释证修复。未运行插帧。
- [Qwen 官方原博客](https://qwenlm.github.io/blog/qwen2-vl/)为 08-29。[09-09 README patch](https://github.com/QwenLM/Qwen3-VL/commit/cf3f9b8e5623.patch)只把评估工具临时 fork 换为 upstream 链，当前来源未支持新的测试协议或原模型 release。
- [Sirius 作者项目](https://infini-ai-lab.github.io/Sirius/)页面的 BibTeX 误填 [2404.11912](https://arxiv.org/abs/2404.11912)，后者题名 TriForce。[Sirius 主干日期片](https://github.com/Infini-AI-Lab/Sirius/commits/main/?since=2024-04-01&until=2024-09-10)可见 08-29/09-03/09-05 authored 时间，提交时间不能单独证已公开。正面采用 09-09 原榜 N45 的论文实验/算法说明角色。
- [作者 Open-MAGVIT2 模型历史](https://huggingface.co/TencentARC/Open-MAGVIT2/commits/main)在 06-15T07:35:13Z 已上传 tokenizer。09-08T16:33:10Z 上传 AR_256_B，09-09T01:27:31Z 与 T01:46:10Z 上传 AR_256_L、XL，均为北京时间 09-09。[作者重定向仓库](https://github.com/TencentARC/SEED-Voken/commits/main?since=2024-04-01&until=2024-09-10)有后续同身份更新。采用同日 AR 工件和 exact-v1，旧 tokenizer 不重计。机构身份为 Tencent ARC 独立项目，未识别为已停止整源的同身份。
- [VILA-U 作者项目](https://hanlab.mit.edu/projects/vila-u)和[作者主干日期片](https://github.com/mit-han-lab/vila-u/commits/main/?since=2024-07-01&until=2024-09-20)不能证 09-09 前另有同核心公开权重/发布。论文首次 arXiv 可见与后来工件分开。
- [Python SDK GitHub release](https://github.com/openai/openai-python/releases/tag/v1.44.1)页面日期 09-09 的嵌入时间 2024-09-09T19:38:35Z，[PyPI](https://pypi.org/pypi/openai/1.44.1/json)为稍晚 UTC 工件。两者均折为北京时间 09-10。未由 SDK 推服务。
- [Apple Developer 同期日程](https://developer.apple.com/news/?id=zvdnvggt)08-26 发布，指定 09-09 10 a.m. PT，当时 PDT，即北京时间 09-10 01:00。美区日期不能替时区。官方 [Apple Podcast](https://podcasts.apple.com/ca/podcast/apple-event-september-9/id1473854035?i=1000668923190)为 09-09 18:40 UTC，BJT 09-10 02:40，是回放渠道。

## 来源入口与实际停止

本次未访问混元整源及已识别同身份或已经明确停止的材料。使用机构固定入口的日级可见截面或具名工件的时间片。融资、招聘、用户案例等只具宣传角色的条目未当作机制。

| 入口原件或分组 | 实际 HTTP / 取样边界 |
| --- | --- |
| [oa_archnews](https://web.archive.org/web/20240904070807id_/https://openai.com/news/)、[oa_changelog](https://developers.openai.com/api/docs/changelog)、[oa_research](https://openai.com/research/)、[oa_1441](https://github.com/openai/openai-python/releases/tag/v1.44.1) | oa_archnews 200, 56,823 B；oa_changelog 200, 589,096 B；oa_research 200, 399,880 B；oa_1441 200, 150,542 B。 |
| [ant_news_old](https://web.archive.org/web/20240905025012id_/https://www.anthropic.com/news)、[ant_research](https://www.anthropic.com/research)、[ant_workspaces](https://www.anthropic.com/news/workspaces)、[ant_releases](https://pypi.org/pypi/anthropic/json) | ant_news_old HTTP Error 429: Too Many Requests；ant_research 200, 365,129 B；ant_workspaces 200, 520,283 B；ant_releases 200, 387,317 B。 |
| [google_dm](https://deepmind.google/research/publications/page/4/)、[google_dmblog](https://deepmind.google/blog/page/9/)、[google_research2024](https://research.google/pubs/?category=2024)、[google_api](https://aistudio.google.com/docs/changelog) | google_dm 200, 143,554 B；google_dmblog 200, 179,906 B；google_research2024 200, 339,231 B；google_api 200, 113,134 B。 |
| [meta_blog](https://ai.meta.com/blog/?page=10)、[meta_research](https://ai.meta.com/research/)、[meta_engineering](https://engineering.fb.com/2024/09/) | meta_blog 200, 212,360 B；meta_research 200, 461,406 B；meta_engineering 200, 64,317 B。 |
| [qwen_index](https://qwenlm.github.io/page/6/)、[qwen_vl](https://qwenlm.github.io/blog/qwen2-vl/)、[qwen_oldrepo](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-08&until=2024-09-10) | qwen_index 200, 17,017 B；qwen_vl 200, 107,523 B；qwen_oldrepo 200, 180,241 B。 |
| [ds_v25](https://www.deepseek.com/en/news/deepseek-v2-5/)、[ds_code](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)、[ds_hist](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-09-08&until=2024-09-10) | ds_v25 200, 114,265 B；ds_code 200, 2,148 B；ds_hist 200, 154,415 B。 |
| [kimi_platform](https://platform.kimi.com/blog)、[kimi_changelog](https://platform.kimi.com/blog/posts/changelog)、[kimi_git](https://github.com/MoonshotAI) | kimi_platform 200, 13,388 B；kimi_changelog 200, 14,815 B；kimi_git 200, 266,974 B。 |
| [zai_res](https://www.zhipuai.cn/zh/research)、[zai_release](https://docs.z.ai/release-notes/new-released)、[glm_repo](https://github.com/zai-org/GLM-4/commits/main/?since=2024-09-08&until=2024-09-10)、[cog_repo](https://github.com/zai-org/CogVideo/commits/main/?since=2024-09-08&until=2024-09-10) | zai_res 200, 1,164,560 B；zai_release 200, 110,828 B；glm_repo 200, 176,405 B；cog_repo 200, 236,727 B。 |
| [seed1_0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)、[seed1_20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true)、[seed1_40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)、[seed2_0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)、[seed2_20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)、[seed2_40](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=40&count=20&order_desc=true) | seed1_0 200, 51,518 B；seed1_20 200, 51,611 B；seed1_40 200, 27,589 B；seed2_0 200, 2,977 B；seed2_20 200, 104 B；seed2_40 200, 104 B。 |
| [ernie_blog](https://ernie.baidu.com/blog/zh/)、[ernie_repo](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-09-08&until=2024-09-10) | ernie_blog 200, 20,400 B；ernie_repo 200, 155,671 B。 |
| [mimo_org](https://github.com/XiaomiMiMo) | mimo_org 200, 252,343 B。 |
| [mini_api_en_9](https://www.minimax.io/api/news?page=9&locale=en)、[mini_api_en_10](https://www.minimax.io/api/news?page=10&locale=en)、[mini_api_zh_9](https://www.minimax.cn/api/news?page=9&locale=zh)、[mini_api_zh_10](https://www.minimax.cn/api/news?page=10&locale=zh)、[mini_global_video](https://www.minimax.io/news/video-01)、[mini_video_api](https://www.minimax.io/news/video-generation-api) | mini_api_en_9 200, 2,211 B；mini_api_en_10 200, 47 B；mini_api_zh_9 200, 3,909 B；mini_api_zh_10 200, 47 B；mini_global_video 200, 87,488 B；mini_video_api 200, 86,688 B。 |
