# Daily Research — 2023-09-17

**规范：** V3
**窗口：** 2023-09-16 ～ 2023-09-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T11:00:37+08:00

## 1. 结论

北京周六没有常规 arXiv 批次，实际回放的是此前周五公告。独立核了 1 个 llama.cpp 家族的多项接口变化：tokenizer 显式携带输入字节长度；StarCoder 从转换到 runtime 有了独立架构路径；Metal 新增 F32，而图测量地址空间预留单独缩小。均为确版静态证据，无构建或 GPU 验证，无需改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [公开 RSS](https://openai.com/news/rss.xml)由 09-13 Dublin 跳到 09-19，无本窗 pubDate | 已检查 | 限 RSS |
| SRC-ANTHROPIC | [同期近邻 Research 页面](https://web.archive.org/web/20230913123147id_/https://www.anthropic.com/research)回放 HTTP 200；最近在 09-13 | 受阻 | 回放不含本窗日档 |
| SRC-GOOGLE-AI | [Research 九月月档](https://research.google/blog/2023/09/)由 09-15 FaceStylizer 至 09-21；[DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)由 09-11 至 09-19；[Google Publications 最近回放](https://web.archive.org/web/20230910200922id_/https://research.google/pubs/)是北京 09-11 | 受阻 | 发布切片已检查；Publications 缺当窗原始日期目录 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)目录 09-12 跳至 09-19，无本窗行 | 已检查 | 限日期目录 |
| SRC-QWEN | 文本 main 有效显示两条北京 09-15 文档变更，当窗筛为 0；VL master 有效空、均无续页。HF 四个具体模型返回 30/36/50/25 条，按 UTC 精确筛当窗为空 | 已检查 | 限两个默认分支与四模型可见修订 |
| SRC-DEEPSEEK | 当窗官网快照定位只得近邻 20231107151928 | 受阻 | 非同期官方日档或制品 |
| SRC-MOONSHOT | [有效 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-15T16%3A00%3A00Z&until=2023-09-16T16%3A00%3A00Z)提交空、无续页，现行 Kimi Blog 无当窗标日，官网近邻 20231210230844 | 受阻 | 不能用项目为空证明站点没有部署 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [项目 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-15T16%3A00%3A00Z&until=2023-09-16T16%3A00%3A00Z)有效空、无续页；[官方 release notes](https://docs.z.ai/release-notes/new-released)未恢复 09-16 当窗；Research 快照近邻为 2026 | 受阻 | 等当期官方正文或目录 |
| SRC-BYTEDANCE-SEED | 由[论文目录](https://seed.bytedance.com/en/public_papers)的真实前端请求恢复 2023 年 US type 1：11 条、无续页，按北京 09-16 筛无目录标日；另实查两地区的 type 2 | 受阻 | type 2 空、2025 近邻均不是同期技术博客档 |
| SRC-BAIDU-ERNIE | [有效 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-15T16%3A00%3A00Z&until=2023-09-16T16%3A00%3A00Z)提交空、无续页；[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)未见当前历史标日，Research 近邻在 2025 | 受阻 | 当期研究或发布环境未恢复 |
| SRC-XIAOMI-MIMO | [MiMo 仓](https://github.com/XiaomiMiMo/MiMo)为 2025 开始的产品线 | 不适用 | 不外推其他项目 |
| SRC-MINIMAX | 中文入口现行 [MiniMax 研究](https://www.minimax.cn/blog)、[技术博客](https://code.minimax.io/docs/techblog)可访问，均未恢复 09-16，原英文 URL Availability 无 closest | 受阻 | 需可核日期的旧站或同期技术正文 |
| SRC-ARXIV | [同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)周五晚无公告；[本窗抓取](https://web.archive.org/web/20230916120922id_/https://arxiv.org/list/cs/new)仍为 Fri 15 Sep 23；DataCite 当窗 0 | 已检查 | 仅官方临时公告或同期邮件可定点重开 |
| SRC-LLAMA-CPP | [主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-15T16%3A00%3A00Z&until=2023-09-16T16%3A00%3A00Z)有效显示 18，无续页，UTC 筛后 10；核 #3170/#3187/#3192/#3132，安全修订 #3194 单列限界 | 已检查 | 主线非 release，源码非运行验证 |

[当日实际查询和筛选](../_sources/daily-20230917/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #3170](https://github.com/ggml-org/llama.cpp/pull/3170) | 2023-09-16 | tokenizer 接口用显式长度避免丢输入；同工程新增 StarCoder、Metal F32 路径并修兼容约束；2 + 2 + 2 = 6，纠错与兼容深入 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER`，[Ch11 联合行为接口](../../../../books/part-02-model/11-tokenizer.md#tokenizer-与-checkpoint-是联合行为接口)；其他事件见 §4 |

## 4. 证据与知识整合

### [llama.cpp #3170](https://github.com/ggml-org/llama.cpp/pull/3170)

[#3170 固定补丁](https://github.com/ggml-org/llama.cpp/commit/b08e75baea294e366628b898e85c0bd359b58115.patch)让 `llama_tokenize_with_model` 把显式 `text_len` 传给 `std::string(text, text_len)`，并要求 C/C++ 调用方迁移签名；没有改写 SentencePiece 训练法。已有测试改动支持作者意图，但不能从合入证明所有 inputs 与 SentencePiece 等价。Ch11 的[联合行为接口](../../../../books/part-02-model/11-tokenizer.md#tokenizer-与-checkpoint-是联合行为接口)已指出字面 round-trip 不证明 token 行为，工程回归应比较实际 token IDs。这里新增的是历史 ABI 实例：底层传入的字节范围必须先一致。

[#3187 固定补丁](https://github.com/ggml-org/llama.cpp/commit/4fe09dfe665c58a753dc9eb638dd4dca1cd35488.patch)新增 StarCoder converter、GGUF tensor map 与 runtime 分支；图中读取 learned position embedding 并按各自 head 数装配 Q/KV。不是把另一个模型的权重换文件名，也没有跑作者未覆盖的变体。Ch42 [部署身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份)已要求一起核架构、分词和 runtime 选择。

[#3192 固定补丁](https://github.com/ggml-org/llama.cpp/commit/8c00b7a6ff38e27fa1e471452b8a480913772c2a.patch)新增 Metal F32 矩阵乘/矩阵向量 kernel 分派；另把 64 位未提交的图测量虚拟地址预留从 1 TiB 改为 128 GiB（32 位仍 1 GiB）。这不是实测显存下降，也不能把支持 F32 说成快于 F16 或低位路径。Ch49 [接口与数值验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)已区分实际 shape 接口和数值验证。

[#3132](https://github.com/ggml-org/llama.cpp/commit/5dbc2b3213126a31d3be4ade8ca042cb93019682.patch)按 CUDA 编译环境区分 compiler assumption 的可用性，恢复 Make 路径的旧版本构建资格；不是测试过所有旧 CUDA 环境。[#3194](https://github.com/ggml-org/llama.cpp/pull/3194)只改 Metal 两个 softmax kernel 的边界判断；将它作为 Ch49 的形状接口验收反例，不据补丁发布授予内存安全保证。各事件不得共用吞吐、兼容、完整性或安全证明。

## 5. 缺口与下一步

- 本窗终态保留项：机构同期档范围见 [DISCOVERY](../_sources/daily-20230917/DISCOVERY.md#机构回放与复核点)，只在收到对应当日官方历史目录、作者正文或制品时重开 §2，缺口不用于正面证据、Books 或无遗漏断言；官方 arXiv 日期例外只重开对应分类。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

复取五个补丁与 PR 合入边界，确认 #3170 的长度签名、#3187 的 GGUF 到运行图、#3192 的 F32 分派与虚拟区间各自成立；旧 CUDA 的编译条件和 Metal softmax 的范围修订单独验，不由一处边界修复担保整个实现。核 Ch11 接口回归、Ch42 执行身份和 Ch49 数值验证，不需 Books 写入。周末来源抽查复取当窗留存的 09-15 三栏原榜及 Seed 带 header 的全年论文切片；可读近邻不代机构历史日档，§5 保留应重开的条件。

结论：通过
