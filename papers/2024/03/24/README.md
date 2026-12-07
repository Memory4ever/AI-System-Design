# Daily Research — 2024-03-24

**规范：** V3
**窗口：** 2024-03-23 ～ 2024-03-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:17:52+08:00

## 1. 结论

本窗已核验的三项新增来自 llama.cpp：查表草稿从请求内扩展到可选历史计数与语料，但仍由目标模型决定提交；新 loader 能把多个 GGUF 文件直接装载成一个逻辑模型；量化器允许对两类物理上独立的张量选不同类型，但共享张量不能靠两个开关变成两份权重。

有界工程切片实返 7 项、完成 7 项筛选，3 个候选家族已核精确合入实现（2 项深入、1 项标准），另 4 个未入选，其中 2 项具名纠错已核影响。论文入口只得到相邻公告和登记对照，不把窗外榜行计作窗口论文。Books 对三项分别比较了现有 owner；Ch48 已完成写后复核，Ch54 不为旧 schema 单独加节，Ch49 已覆盖。历史目录／Step 预览技术原件的限制见 §5。

## 2. 来源覆盖

[发现、分页、身份与排除记录](../_sources/daily-20240324/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 的 2024 年 3 月段，最近邻 `03-21 JetBrains`、`03-25 Sora first impressions` | 已检查 | 可见历史段未检出本日技术事件 |
| SRC-ANTHROPIC | Research / alignment 新闻历史切片，核 `03-04 Claude 3`、`03-13 Haiku` 与 `03-22/23/24` 日期主题查询 | 已检查 | 动态 Research 页不是完整历史镜像，未发现具体本窗技术线索 |
| SRC-GOOGLE-AI | DeepMind Blog 第 9 页 March 分组，Google Research 三月日期档和作者域补检；核 `ScreenAI`、`SIMA` 等边界 | 已检查 | 博客/站内可见条目中无可归属的本日技术事件 |
| SRC-META-AI | Research/历史 Blog 第 8 页切片，`03-20 SceneScript` 与后续 OpenEQA，配合作者域限日补查 | 已检查 | 无可归属的本日技术事件 |
| SRC-QWEN | Blog 第 8 页 `02-04 Qwen1.5` 和 `03-28 Qwen1.5-MoE-A2.7B` 之间的本日，另追已有家族身份 | 已检查 | 无；仅认各原件实际公开口径 |
| SRC-DEEPSEEK | DeepSeek-VL 作者 release 与 DeepSeekMath 家族，公开主页及 03-22/23/24 作者域限日补检 | 已检查 | VL 的 `03-11/13/14` 窗外；当前网站非完整历史发布流水 |
| SRC-MOONSHOT | 官方 Blog 可见下界 `05-29`，再用作者仓、长上下文限日查询 | 受阻 | 未恢复该日作者历史目录，不把当前起页当作旧日无新增证据 |
| SRC-TENCENT-HUNYUAN | 用户暂停；未访问本源及不可分等价材料 | 受阻 | 未获恢复授权，不列入覆盖断言 |
| SRC-ZAI | Research、当前发布说明与 GLM-4 作者技术稿/开放项目的日期锚 | 受阻 | 窗内无具名机制正文；目录/发布说明不是本窗历史快照 |
| SRC-BYTEDANCE-SEED | 官方 Public papers/Research，公开 API type 1 查到 token 40 为 `47/52`，type 2 查到 token 20 为 `2/31`；可见时间字段按北京时间限日 | 受阻 | 可见记录未命中；响应 `total` 与实返不同，无法验证未返回部分 |
| SRC-BAIDU-ERNIE | ERNIE Blog 与官方项目，按本日和 ERNIE 家族限日补检 | 受阻 | 当前目录与 ERNIE 4.5 不是旧档，无具名当日技术原件 |
| SRC-XIAOMI-MIMO | MiMo 作者入口和公开报告开端在 2025 | 不适用 | 限该研究源，不等于整个小米机构 |
| SRC-MINIMAX | 中英文技术 Blog、官方仓及 Agent Blog 范围，当前历史下界最早为 2025-01-15，定点查 2024-03-23 | 受阻 | 尚无能够覆盖该日的作者历史目录 |
| SRC-ARXIV | 官方 EDT 日程、五个窗内原件捕获及周一邻榜、DataCite `registered` 独立查询与正控 | 已检查 | 没有发现可归属本窗的公告；各窗内原件均是周五榜，不作无遗漏或异常发刊不可能保证 |
| SRC-LLAMA-CPP | 当窗的端侧权重/量化与 decoding 变更触发；项目默认分支有界查询 7 项，核各具体 PR 与 diff | 已检查 | 仅公开合入，不假定相关 PR 当天首开或已经部署生产 |
| 表外：[上海全球开发者先锋大会 03-23 具名线索](https://www.shanghai.gov.cn/nw4411/20240324/24342d87aa4346dabd3f3883a35edfeb.html) | 沿万卷、RWKV-6 和 Step 系列回查同版作者材料；不按会场清单扫两日 | 受阻 | 前两项未识别可与已公开版本区分的本日新增；Step 当日技术原件未恢复（§5） |

其余按需来源没有发现具体触发；没有扫描每周组，也未访问已暂停的 OpenReview 项。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [#5479：上下文与词频查表草稿](https://github.com/ggml-org/llama.cpp/pull/5479) | 2024-03-23 | 上下文重复不足时，把上下文、可持久历史与通用语料拆为不同生命周期的候选源；需独立选择 cache 安置与回退策略。2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 三层 n-gram 候选](../../../../books/part-05-inference-system/48-speculative-decoding.md#历史-logits-与-n-gram-cache-只能提出候选) |
| [#6187：多文件 GGUF 模型加载](https://github.com/ggml-org/llama.cpp/pull/6187) | 2024-03-23 | 分文件交付不再需要先拼成一个容器；loader 按源文件及 offset 消费完整逻辑模型，改变产物版本/后端 buffer 兼容和加载选择。2 + 2 + 2 = 6 | 深入完成 | 仅报告：保留旧 schema 实现与迁移事实，不重复 [Ch54 的逻辑表示/驻留边界](../../../../books/part-05-inference-system/54-gpu-memory.md#先分清逻辑表示与真正驻留的对象) |
| [#6239：分别指定输出与输入词表权重的类型](https://github.com/ggml-org/llama.cpp/pull/6239) | 2024-03-23 | 在全局量化策略之外，给两个物理上独立的权重张量提供局部格式选择，以分别检验 artifact 大小与质量；tied 权重不适用两份独立选择。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 Output Projection 与 tied embedding](../../../../books/part-05-inference-system/49-tensorrt-llm.md#output-projection-也有精确与近似两条执行路径) |

## 4. 证据与知识整合

### [#5479：上下文与词频查表草稿](https://github.com/ggml-org/llama.cpp/pull/5479)

正式合入 `2024-03-23T00:24:36Z`；本次读[合入代码 `50ccaf5`](https://github.com/ggml-org/llama.cpp/commit/50ccaf5eacb50a2ca378a4ef0dc7aeb45fead652)，不以提前打开 PR 的时刻或先前查表 demo 作为该版本日期。原查表路径从输入历史找重复后缀及其后续 token；[合入 n-gram selector](https://github.com/ggml-org/llama.cpp/blob/50ccaf5eacb50a2ca378a4ef0dc7aeb45fead652/common/ngram-cache.cpp#L88-L192) 在当前上下文优先，未出合格候选时尝试跨运行计数，最后用静态语料表。前两路找长到短的匹配，静态频次可给相同 continuation 加权；频次相乘只是排序代理，另核主表样本量和主表该 continuation 的占比。静态回退也有计数/占比要求；不满足时提前停止起草。

[合入 `lookup.cpp`](https://github.com/ggml-org/llama.cpp/blob/50ccaf5eacb50a2ca378a4ef0dc7aeb45fead652/examples/lookup/lookup.cpp#L49-L230) 显示三个状态的权限不同：上下文表由输入与 target 采出的实际序列更新（不持久化未被目标采中的猜测）；静态表是外部较宽语料的只读补充；给动态表指定文件时，退出把当前上下文计数合并并保存作随后运行的候选。三表只能起草：对 target batch 的 logits 逐位置执行 target sampling，只复用相等的连续草稿位置，首个不匹配位置保留 target token，清后续未验 KV。这里不是把计数正规化成另一个 draft LM 后使用 `q/p`。该示例依赖同 tokenizer/token-ID 语义（并有词表上界检查）；动态持久化会涉及已接受输出和 prompt，服务化的 cache identity、租户隔离/关闭与费用必须另验，没有从这份示例推导生产隐私或任意 sampler 的有限精度逐 token 重放。

作者 PR 初帖给的是开发阶段 3×P40、Miqu-70B `Q5_K_M`、`temp=0`、单提示、上下文上限 4,096、最多生成 1,024 的局部对照；作者报告草稿变长后速度非单调，部分长度改变生成内容。该表不绑定最终合入，重复次数和 TTFT/P95 为 `Not Disclosed`，单提示不适用多请求并发/SLO 推断。最终示例把 cache 初始化及退出落盘置于 decode 计时之外，另需计入建表、存储、重载和验证，本文未跑模型。[Ch48 该节首段](../../../../books/part-05-inference-system/48-speculative-decoding.md#历史-logits-与-n-gram-cache-只能提出候选) 已补入不依赖历史 logits 的三种查表候选数据寿命与回退次序；未移植开发阶段吞吐数字。

### [#6187：多文件 GGUF 模型加载](https://github.com/ggml-org/llama.cpp/pull/6187)

正式合入 `2024-03-22T18:00:02Z`（北京时间 03-23），对照此前已有的 [gguf-split #6135](https://github.com/ggml-org/llama.cpp/pull/6135)。[合入 `dba1af6` 的 loader](https://github.com/ggml-org/llama.cpp/blob/dba1af612926cbd4ebe2d876277af1e3305177e0/llama.cpp#L2875-L2937) 从首片和规范文件名确定片集，构建 tensor 索引时用各片 metadata 确定 `(file index, data offset)`，校验记录的张量总数；拒绝以非首片启动、缺片或计数不匹配。[映射与实际读权重](https://github.com/ggml-org/llama.cpp/blob/dba1af612926cbd4ebe2d876277af1e3305177e0/llama.cpp#L3188-L3303) 可为每个文件独立 mmap；支持直接映射的 backend 可按片来源指向对应 buffer，其余路径仍可能复制/读入。文件数量不改变计算图，不能推出 tensor parallel、总权重字节或峰值驻留下降。

`general.split` / `general.split_count` 被新 split 键替代并加入 `split.tensors.count`；旧 split artifact 要经相容工具重并、重拆，而不是改名就能载。作者 PR 给的是 Phi-2 `Q4_0` 拆分/装载/单文件回归示例及 CPU、CUDA full/partial offload 和 Metal 检查记录；不是本文独立运行结果，也没有 cold-load/峰值 RSS、HBM 或推理吞吐对照。部署应分别验证完整片集和 loader 匹配、实际后端的 copy / map / ownership 以及目标配置的驻留。Ch54 已分对象逻辑大小与真实驻留；本案的新 split schema、错误路径与迁移只属于此次交付，放在报告而不重复改书。

### [#6239：分别指定输出与输入词表权重的类型](https://github.com/ggml-org/llama.cpp/pull/6239)

正式合入 `2024-03-22T18:47:14Z`（北京时间 03-23）；读 [合入 `1d0331c`](https://github.com/ggml-org/llama.cpp/commit/1d0331c12a2f2a6296b471232bd4e66fbf06e6a1)。[角色选择和优先分支](https://github.com/ggml-org/llama.cpp/blob/1d0331c12a2f2a6296b471232bd4e66fbf06e6a1/llama.cpp#L12113-L12183) 对独立 `output.weight` 与普通 `token_embd.weight` 分别应用用户选择；未指定沿用启发式。没有独立 output tensor 的共享架构，embedding 走 output 角色，不能解释为为同一份存储同时设两个独立 dtype。[导出门限](https://github.com/ggml-org/llama.cpp/blob/1d0331c12a2f2a6296b471232bd4e66fbf06e6a1/llama.cpp#L12584-L12620) 表明该角色选择器只用于符合条件的权重和非 pure 的量化默认类型；`--leave-output-tensor` 在此版判断的是物理 `output.weight`，不是所有 tied 架构的输出功能。后续还有[shape 约束与格式 fallback](https://github.com/ggml-org/llama.cpp/blob/1d0331c12a2f2a6296b471232bd4e66fbf06e6a1/llama.cpp#L12357-L12389)，不能从参数解析成功保证最终产物采用指定类型。

PR 说明了用于固定 embedding/head 口径、单独扫质量/大小的用途，未给同 workload 对照或目标 kernel 加速证据。仅采实施接口，不把它当模型压缩算法或生产硬件认证。Ch49 的 output/tied embedding 段已包含共享与另存副本的物理区别，并要求用真实目标质量/驻留验收；此旧 CLI 选择语义保留在日报即可。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 终态保留项：GDC 03-23 曾有 [Step 系列现场披露线索](https://www.shanghai.gov.cn/nw4411/20240324/24342d87aa4346dabd3f3883a35edfeb.html)，未找到可辨识 Step-1 / Step-1V / Step-2 Preview 当时版本的[作者技术公开](https://platform.stepfun.com/)或可访问原演讲技术部分。名义参数/MoE 标签与效果宣传不足以区分设计增量和其运行边界；不用于正面证据、Books、性能或无遗漏断言。只在获得当日原演讲技术材料、作者卡片/报告，或同版本有日期的公开实现和可比评价时重开 §2 的这条线索；不以后来 Step-2 正式版材料倒推。
- 终态保留项：Seed 查至公开末页仍只有 `47/52`、`2/31`；只在恢复该窗且带身份、日期的官方列表或具名遗漏原件时重开 Seed。Moonshot、Z.ai、Baidu ERNIE、MiniMax 仅作可见档有界检查；只有恢复覆盖该窗的机构历史列表或本窗具名作者原件才局部复核。上述限制不支撑空日或无遗漏，也不阻塞已有具名实现的证据。
- 如果以后出现本日 arXiv 的具体异常公告或具名作者早稿，按[公告/登记边界](../_sources/daily-20240324/DISCOVERY.md#arxiv-公告边界)重开对应事件，不重跑周五邻榜。暂停项只随用户明确恢复授权重开，当前没有执行动作。

窗外线索：Mistral 社区 base v0.2 已见首权重上传为北京时间 `03-24`，不是本窗；如后续查对应日报，只核该具名 artifact 及可证首公开，不移动 Instruct 或旧候选日期。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核 3 个入选实现与并合时间，确认 7 项工程切片而非整个仓库。#5479 的三类候选只在 target 核销后才生效，早期 PR 对照未外推到最终合入；#6187 的 mmap 与 schema 变化不证明 HBM 降低或张量并行；#6239 只采用实际 selector 与 tied tensor 范围。复核 #6253 的 stdio 子进程行为修正和 #6237 的旧转换例局部兼容；均不否认其真实缺陷，只不抽象为新增通用机制。另查周六五个原件捕获、正控范围、Step 技术原件缺失与 Mistral 窗外线索；没有用相邻公榜代替目标窗。Ch48 实际落盘和前后文由未编辑该章的本日作者核对，另外两项不重复改书。V3、链接和空白检查通过。
