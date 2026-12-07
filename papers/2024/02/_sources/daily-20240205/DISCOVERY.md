# 发现与证据 — 2024-02-05 Daily

来源窗 2024-02-04 北京时间；UTC `[2024-02-03 16:00, 2024-02-04 16:00)`。本日单独加载入口和合同。未启用腾讯混元、Catchup 或每周发现。

## 来源查询与停止位置

- arXiv 实读 [02-04 02:03:10Z 原榜](https://web.archive.org/web/20240204020310id_/https://arxiv.org/list/cs/new)，SHA-256 `db3db5f1fd7fcd06051bc3c2b5f02121950eb0890e1f1b7d0f9e0be5e8136448`，三段全是 Fri 02-02，379/49/215 共 643。[同期官方排期](https://github.com/arXiv/arxiv-docs/blob/13add154e884df8501b38a929340c452660dac29/source/help/availability.md#L10-L43)周日美东 20:00 公告已经是北京时间 02-05 09:00。[本窗 DataCite](https://api.datacite.org/dois?query=registered%3A%5B2024-02-03T16%3A00%3A00.000Z%20TO%202024-02-04T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=1)返回 `total=0,totalPages=0,page=1`，不作为空修订断言。旧榜不重复筛选。
- 机构主题补检：`"2024-02-04"`/`"February 4, 2024"` 与官方域、训练/推理/架构/多模态关键词。OpenAI 官方 RSS 逐项转换 1441 个日期，无本窗、邻近 01-31 和 02-13。Anthropic [02-05 Research 回放](https://web.archive.org/web/20240205050027id_/https://www.anthropic.com/research)实读最新 `publishedOn` 01-14，未恢复当窗 Research/News 完整切片。Meta [02-05 Research](https://web.archive.org/web/20240205052550id_/https://ai.meta.com/research/)是旧工作精选。Google [二月博客](https://research.google/blog/2024/02/)与 [DeepMind 第 6 页](https://deepmind.google/research/publications/page/6/)目标日夹在 02-02/02-06；[02-07 Google 普通论文库原件](https://web.archive.org/web/20240207043104id_/https://research.google/pubs/)首屏未提供可限定目标日的条目日期。
- DeepSeek 只恢复产品近档和具名发布；[作者 DeepSeek-Math 7B 提交历史](https://huggingface.co/deepseek-ai/deepseek-math-7b-base/commits/main)最早两条分别 02-05 08:10:45Z 仓初始化、09:06:11Z 模型上传，均后窗，不能据下一窗对象断言本窗官网无技术发布。[Kimi 02-01 北京时间旧页](https://web.archive.org/web/20240131172124id_/https://kimi.moonshot.cn/)仅产品，平台注册博客最早 2024-05-29。Z.ai 只定位现接口和 2026 Research 快照，缺当窗可读日期切片。Seed 2024 论文按公开页 US 语种头返回 `19/18/10`，沿 `0→20→40`，`has_more=false`；实际 47 枚 ID、声明 52，01-19/02-23 夹界、在窗返回零；两语种博客当前各只见二项且不在窗，未返回项不计。Baidu 2024 年[千帆变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 02-02/02-05 之间无条，旧技术博客未恢复。MiMo 2025-04 才公告开源项目，不适用于此窗。MiniMax 中文 API p9 最早 2024-10-23、五项、无下一页。混元保持暂停。

## Qwen 制品与版本

[首发博客](https://qwenlm.github.io/blog/qwen1.5/)标题署 02-04，作者 RSS 的原值 `Sun, 04 Feb 2024 13:33:00 +0800`。实读[02-06 北京时间早期博客原件](https://web.archive.org/web/20240205162344id_/https://qwenlm.github.io/blog/qwen1.5/)，87,204 B，SHA-256 `c886a60b5f69c709e15984a87968c5c12c20d8f7975402ed375699abff0f5bb0`。早版明确六档、base/chat、量化与 Transformers 原生接入；不能由现页新增表格行倒填首发型号。对照 [7B 固定 config](https://huggingface.co/Qwen/Qwen1.5-7B/raw/9dedb0ec5a2e89303a5123f4cf1701460805f82c/config.json)、[72B 固定 config](https://huggingface.co/Qwen/Qwen1.5-72B/raw/a3dcaf7d3ae0ee874e4a2f92817037903fcac5e4/config.json)：`model_type=qwen2`，Q/KV heads 分别 `32/32`、`64/64`，`max_position_embeddings=32768`、`use_sliding_window=false`；只说明这两个版本，不断言家族全部是同一 Attention 变体或长上下文质量有保证。[7B 不可变文件目录](https://huggingface.co/api/models/Qwen/Qwen1.5-7B/tree/9dedb0ec5a2e89303a5123f4cf1701460805f82c)现可见 15 文件（含四份 safetensors、index、tokenizer 和 generation config），不下载权重。对应配置提交时间确早于 02-04 发布；不从随时可回看的 Git 历史推当时访问状态。06 日快照、当日日期化公告及 RSS 闭合发布事件，不把该日写成最早提交日。

早期博客 `Aligning with Human Preference` 声明 DPO/PPO 用于对齐，但未给各 checkpoint 的算法分配、配平消融或训练算力。MT-Bench 是作者报告三次种子均值与标准差；72B-chat 8.61（0.04）不等人评效应大小。AlpacaEval 2.0 的长度列不能补成配平训练证据。支持通用库原生接入降低专有加载胶水的工程边界；不支持相同模型在不同 runtime 的输出一致、32K 有效利用或泛化排名。Ch35 已要求 config、tokenizer、runtime 和数值/行为回归联合验收；不补写版本特例。

## 主线制品与作用边界

由模型量化/设备部署的具体更新触发 [llama.cpp 官方主线](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-03&until=2024-02-05)。首批 24 条跨目标日起止；按 `committedDate` 转北京日期保留 6 条。下列为具体主线事件，不把旧 PR 创建当作第一份正文，也不扩扫开发分支：

| 主线时刻（BJT） | 处理 |
| --- | --- |
| 16:39:58，[#5302 精确补丁](https://github.com/ggml-org/llama.cpp/commit/5ed26e1fc9fab4ce96ecf2d84183fe45bdcab0d4.patch) | 新增同 collector 继续扫描、前缀 chunk 截断和多文件输入，旧 imatrix 收集依据见 [#4861](https://github.com/ggml-org/llama.cpp/pull/4861)。这个版本多文件顺序载入同一张 `m_stats`，同名项 `resize` 后读入数组并赋新的 `ncall`，没有把旧值与新值按样本累加，不能说分片汇总等同一次完整校准。继续扫描的文件与当前 corpus/model 是否匹配也非代码认证。只核可信本地产物的统计语义，不做未授权的输入构造。未跑量化或质量复测。 |
| 01:15:00，[#5301 精确补丁](https://github.com/ggml-org/llama.cpp/commit/e920ed393d989ed35625ddaf182ebb52cda07fcd.patch) | 与 [原 Vulkan 后端 #2059](https://github.com/ggml-org/llama.cpp/pull/2059)为同一后端的重要修订：Intel vendor 改走 small pipeline，代码新增校验/测试入口，包含 cpu/device 反量化对照；[最终函数表](https://github.com/ggml-org/llama.cpp/blob/e920ed393d989ed35625ddaf182ebb52cda07fcd/ggml-vulkan.cpp#L4774-L4790) `set/get/cpy_tensor_async` 仍为 `NULL`，不能把补丁中内部传输逻辑推为公开 async 能力。不同 dtype、alignment、driver 及整图 SLO 未实测。 |
| 03:14:59，[#5309 Makefile](https://github.com/ggml-org/llama.cpp/commit/3cc5ed353c07201d8d5b98b0a4713ab633da6d04.patch) | 非特定分支加 `-O3`，CUDA 部分用 `+= -use_fast_math`，不覆盖前面选项。这是构建与性能对照的真实配置差异；既没有定量内核运行对照，也没有新调度或数值机制。按纠错信号核精确差分后仅保留在本源记录中。 |
| 03:13:07，[Nix Vulkan](https://github.com/ggml-org/llama.cpp/commit/60ecf099eddfe70fec797ef6790572e452054add.patch) | 增可选 Nix 构建路径；patch `Date` 为旧作者时间，用当窗主线纳入，不将启用依赖记作后端机制首发。 |
| 12:18:51、03:15:13，[#5298 CMake](https://github.com/ggml-org/llama.cpp/commit/277fad30c60ef3559dc2d01b19d05e659d40a824.patch) 与 [#5310 NVCC banner](https://github.com/ggml-org/llama.cpp/commit/3c0d25c4756742ebf15ad44700fabc0700c638bd.patch) | 版本字符串类型修正与编译器版本输出；不作为目标 GPU 正确或性能证据。 |
