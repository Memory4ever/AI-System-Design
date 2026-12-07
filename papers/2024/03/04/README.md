# Daily Research — 2024-03-04

**规范：** V3
**窗口：** 2024-03-03 ～ 2024-03-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:59:48+08:00

## 1. 结论

本窗入选并深入审阅 **1 个家族（llama.cpp）**。四个已合并的实现改动暴露了两类接口错误：一是把“逻辑上应该正确”当成“目标 kernel 已正确执行”（低比特码本查表和 CUDA 跨 warp 归约）；二是把一个控制字段当成另一层状态的证明（CPU 中止接口不代表 GPU 停止，KV 分配游标不代表会话快照必须覆盖的范围）。书稿已经承载这些原则，本日保留具体历史反例，不修改 Books。

arXiv 的周末窗口未建立当日公告候选。官方排期、精确 DOI 登记窗的对照和具名论文的日期核验见[原始记录](../_sources/daily-20240304/DISCOVERY.md#arxiv)。这是有界来源核查，不包含暂停的混元来源，也不是对其他分发渠道的全覆盖声明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research / Milestone 和官方域 03-01～03-05 的模型/训练/系统发布补检；Sora 技术正文标 02-15 | 已检查 | 只覆盖可回指的官方公开记录 |
| SRC-ANTHROPIC | Research 和 Newsroom 的 02-29～03-04 历史段；Claude 3 原公告为 03-04，不归本窗 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind News 归档第 9 页 02～03 月段、Google Research 2024 年 Publications 与 3 月 Blog；核了 Gemma、SIMA、Social Learning 等近邻日期 | 已检查 | Publications 年筛选不替论文首公开日期 |
| SRC-META-AI | FAIR Research 官网与 Meta AI Blog 第 8 页跨过 02-15～03-20 边界；官方域补检基础模型、多模态和训练发布 | 已检查 | 不以现行滚动 Research 首页证明历史全量 |
| SRC-QWEN | 官方博客第 8 页 Qwen1.5（02-04）至 Qwen1.5-MoE（03-28）段；第 9 页确认更早边界 | 已检查 | 无 |
| SRC-DEEPSEEK | 官方 News/API 更新历史与 DeepSeek-LLM、MoE、Math 原项目定点核对 | 已检查 | News 直连限流，使用原项目与官方发布记录交叉核查 |
| SRC-MOONSHOT | Kimi 平台技术博客和 changelog 可见历史、MoonshotAI 仓库的长上下文/模型/Agent 入口与邻近官方域补检 | 已检查 | 现行平台目录可见首批日期晚于窗口 |
| SRC-TENCENT-HUNYUAN | 按用户暂停范围不请求官方页或同族替代入口 | 受阻 | 用户明确恢复后才重开 |
| SRC-ZAI | 先查 Zhipu Research，再核官方里程碑、ChatGLM3/GLM-4 发布记录和 release notes | 已检查 | 以近邻官宣和原项目为界，不据新站首页推断完整历史 |
| SRC-BYTEDANCE-SEED | 官方 Research、Public Papers 与 ByteDance-Seed 原仓定点；独立补查在 2024 年筛加 `x-tt-locale: US` 后可读论文 47/52、博客 2/31，实返条目无当日目录日期 | 受阻 | 有效分页读完但计数不齐，不能证明历史覆盖完整；见 §5 |
| SRC-BAIDU-ERNIE | 官方中文技术博客、ERNIE 仓库及百度发稿的 ERNIE 4.0 发布，限定基础模型、训练和推理技术 | 已检查 | 现行博客和仓库偏向较新模型；早期用当事方发布交叉核对 |
| SRC-XIAOMI-MIMO | 官方模型与 XiaomiMiMo/MiMo 原始项目；MiMo-7B 首代原报告在 2025 年 | 不适用 | 目标日期该研究系列未上线 |
| SRC-MINIMAX | 中英文技术博客、Agent Tech Blog、MiniMax-AI 和官方 abab6.5 正文（04-17） | 已检查 | 现行工程博客未覆盖早期全量历史 |
| SRC-ARXIV | 本窗北京时间/ET 排期与 DataCite arxiv.content 登记窗；12 类主题合并的有界提交侧补检、具名 DOI 对照 | 已检查 | cs.CL 近榜无对应存档命中；登记仅作日期证据之一，不证明全球首发 |
| SRC-LLAMA-CPP | 项目合并历史的窗口前后边界；逐一复查本窗相关 PR 的 merged 事件、合并版本和必要 patch | 已检查 | 仅静态核验这批实现事件，未构建、未复现 |

[入口、日期、排除理由与停止范围](../_sources/daily-20240304/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：IQ3_S AVX、CPU 计算中止、碎片化 KV 快照与 CUDA softmax 修正](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-02&until=2024-03-04) | 2024-03-03 | 从算术等价或控制字段推定执行正确会漏掉目标路径的错误；本批修正为代码路径、数据保存范围和取消传播增加了分别验收的依据。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42 请求状态机与恢复契约](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机)，`INFER-TENSORRT-LLM` [Ch49 执行资源生命周期与低比特契约](../../../../books/part-05-inference-system/49-tensorrt-llm.md#计算图要保留状态速率与资源生命周期)；两条补充接口仅报告 |

## 4. 证据与知识整合

### [llama.cpp：IQ3_S AVX、CPU 计算中止、碎片化 KV 快照与 CUDA softmax 修正](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-02&until=2024-03-04)

- **低比特路径。** [#5834](https://github.com/ggml-org/llama.cpp/pull/5834) 在 [`494c870`](https://github.com/ggml-org/llama.cpp/commit/494c87032613e31c0be99b2735e732871f2c4e4d) 修正 `ggml_vec_dot_iq3_s_q8_K` 的向量组装：手工组装查表结果时，一个 lane 重复取索引 1 并漏掉索引 2；它后续与对应 Q8_K 数据点积，因此错误不是量化分辨率造成的。项目报告说由后端算子测试发现。修正不改变码本或精度配方；没有把原优化 PR 的速度或困惑度数字算给这个修复，也不推广为其他架构的 bitwise 等价。Ch49「先定义低比特表示，再讨论 Kernel」已经要求把编码、消费路径和目标 kernel 的参考结果一起验收。
- **共享缓冲区。** [#5853](https://github.com/ggml-org/llama.cpp/pull/5853) 在 [`67be2ce`](https://github.com/ggml-org/llama.cpp/commit/67be2ce1015d070b3b2cd488bcb041eefb61de72) 的 `soft_max_f32` 多 warp 分支加 block barrier：各 warp 先读完 max 归约的 `buf_iw`，首 warp 才能把同一段 shared memory 清零用于 exp-sum。写者报告 compute-sanitizer 发现竞争；patch 支持同步位置与作用域，不证明所有 shape、其它 kernel 或 GPU 已无竞态。缺少可比的 barrier 成本测量，不作性能结论。Ch49「计算图要保留状态、速率与资源生命周期」明确区分数据供给依赖和有限 buffer 的覆盖次序；这里是同一不变量的旧反例。
- **取消传播。** [#5409](https://github.com/ggml-org/llama.cpp/pull/5409) 在 [`4a6e2d6`](https://github.com/ggml-org/llama.cpp/commit/4a6e2d6142ab815c964924896891e9ab3e050632) 把 callback 和调用方数据从 `llama_context_params` 或 setter 交给 CPU backend，在 ggml graph 工作路径的检查点协作中止。它不是打断已提交 GPU kernel、取消事务回滚、完整 HTTP request 取消，也没有固定中止延迟的对照。Ch42「请求状态机」已经把取消请求、执行层确认与资源实际回收分开。
- **碎片化缓存。** [#5840](https://github.com/ggml-org/llama.cpp/pull/5840) 在 [`de9692a`](https://github.com/ggml-org/llama.cpp/commit/de9692a7d2db66e29e5cb373c6551acc49145ccd) 让 `llama_copy_state_data_internal` 取最高有效物理 cell 下标加一做 K/V 及 cell 元数据范围，而不是把当前分配 head 当快照边界；还修复 slot 0 为唯一有效 cell 时的上界计算、V 行 stride，恢复时清掉范围外 cell 元数据。范围内仍可有洞，没有重新排列 KV 或引入分页。作者认为旧会话文件仍可读，原问题已遗漏的 KV 并不会因此复原；没有验证跨版本/跨后端恢复或多序列大小估计（代码尚有多 seq_id 的 TODO）。Ch42 [Graph-bound Execution State 需要独立的 Restore Contract](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#graph-bound-execution-state-需要独立的-restore-contract) 已要求捕获后续确实读取的全部 live state 与 valid-range metadata。

同窗 [#5836](https://github.com/ggml-org/llama.cpp/pull/5836) 另说明入口 HTTP thread pool 可低于推理 slot 所需的并发，改 default 时留额外线程，并保留手工设置；这是该 server 的边界，不是模型并行性能结论。[#5849](https://github.com/ggml-org/llama.cpp/pull/5849) 将 embedding pooling 变成可覆盖的运行参数，未指定时读 GGUF 模型默认，再无默认则用 none；这改变接口取值优先级，不是新的 pooling 算法，也没有证明下游检索质量。两项不单计候选，也不进入 Books。

证据来自合并实现、作者说明与有名的检查信号；未独立运行或复现。模型、硬件、长度、batch、并发、SLO 与耗时没有足以支持本批性能估计的成套对照。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- `SRC-TENCENT-HUNYUAN` 用户暂停。未检查 [官方 Research](https://hunyuan.tencent.com/research) 或不可分割的等价来源；只在用户明确恢复该来源后重开本窗。
- `SRC-BYTEDANCE-SEED` [官方 2024 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)从无语言头只返回计数，恢复到有语言头时可读 47/52 篇论文、2/31 篇博客；未见 03-03 目录记录，但不能以实返差额证明零命中。需要带标题、日期和原文链接的缺项、完整官方历史快照或可限定到本窗的原始作者发布，只定点重开 Seed。

窗外线索：Anthropic 的 [Claude 3](https://www.anthropic.com/news/claude-3-family) 官方首发日期为 03-04（另日核验）；[FAC²E](https://arxiv.org/abs/2403.00126v1) 的 arXiv 公告约束在北京时间 03-04；[On the Compressibility of Quantized Large Language Models](https://arxiv.org/abs/2403.01384v1) 的 arXiv 公告约束在 03-05。后两项只限定 arXiv 渠道、不判全球首发或其他日期准入；不改既有候选归属。窗外不阻塞本日。

## 6. 复核

复核者：`root`（未撰写本报告的独立复核角色）
结论：通过

核对 14 个每日来源、一项触发与实际停止范围；用 arXiv 周末排期、精确登记窗的阳性对照、两条定点题摘及公告上下界区别提交与本日公开。复查全部入选（一个项目家族）四项主线合入、主要代码差分与两项有限接口旁证。抽检 #5832 的条件性测试、#5821 的兼容性边界和 #5839 的 CI 排除，例行工作流没有逐个读补丁；跨窗 PR 的真实日期不挪动。补用 Seed 的官方语言头恢复部分记录，差额仍留 §5。Ch42 和 Ch49 的已有正文确有取消、状态恢复和执行资源边界，无实际 Books 写入；V3 结构校验通过，未复现历史代码。
