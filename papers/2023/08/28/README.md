# Daily Research — 2023-08-28

**规范：** V3
**窗口：** 2023-08-27 ～ 2023-08-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T11:05:47+08:00

## 1. 结论

独立复核了 2 个家族。llama.cpp 的 GGUF v2 扩展文件字段宽度，同时在 C reader 明示兼容方向；同窗 Falcon CUDA 修订将非连续视图显式物化以满足当版 RoPE 消费端。WizardCoder 13B 初始权重树、配置及公共评审均落在本窗，不能用前一天 34B 的注意力配置或排行榜替代。现有 Books 已覆盖相关验收原则，无需写入。

本窗没有同期 arXiv 的常规公告时隙：美东周日 20:00 是北京时间 08-28 08:00，落在下一份日报的来源窗。不把“没有常规时隙”扩展为其它来源没有周末发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)按北京时间筛，近邻为 08-24 Scale 合作及 08-28 ChatGPT Enterprise | 已检查 | 限 RSS 可见范围，不把次日产品发布日期搬入 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 [Alignment](https://alignment.anthropic.com/)的八月历史可见切片 | 受阻 | 无同期完整研究目录；旧的影响函数说明属 08-08 |
| SRC-GOOGLE-AI | [Google Research 八月目录](https://research.google/blog/2023/08/)在 08-25 后接 08-28；[DeepMind 新闻页](https://deepmind.google/blog/page/10/)夹在 RT-2 与 SynthID 之间 | 受阻 | 可见新闻未命中；不能替代当期出版原档 |
| SRC-META-AI | [出版目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)邻近 08-25/08-30；[Code Llama](https://ai.meta.com/blog/code-llama-large-language-model-coding/)官方标 08-24 | 已检查 | 限相邻条目和实际公开目录 |
| SRC-QWEN | [作者项目](https://github.com/QwenLM/Qwen-VL)与 [基座](https://huggingface.co/api/models/Qwen/Qwen-VL/commits/main)、[Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main) main 的 08-25/08-28 边界 | 已检查 | 两个仓的可见提交无本窗命中；不代别的分发渠道 |
| SRC-DEEPSEEK | [作者制品时间顺序](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)的现存最早项在 10 月 | 受阻 | 缺同期研究原件，不从仓库创建日期推整日无发布 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)可见最早 2024-05-29，另查[组织入口](https://github.com/MoonshotAI) | 受阻 | 缺同时期带日期项目或公开原档 |
| SRC-TENCENT-HUNYUAN | 暂停 | 受阻 | 未访问，不计作覆盖 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)、[ChatGLM2 作者史](https://github.com/zai-org/ChatGLM2-6B#更新信息) | 受阻 | 当前入口和邻近产品史不代本窗研究原件 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)11 项，最近 MagicEdit 为 08-28；博客类型 0 项 | 已检查 | 限现行两目录；08-28 目录条目不能提前归日 |
| SRC-BAIDU-ERNIE | [2023-08 平台表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)止于 08-25 私有资源池的 ERNIE-Lite-8K-0725 训练适配 | 受阻 | 平台表不是同期论文与技术报告原档 |
| SRC-XIAOMI-MIMO | [MiMo 系列](https://github.com/XiaomiMiMo/MiMo)始于 2025 | 不适用 | 仅针对注册的 MiMo 系列 |
| SRC-MINIMAX | [官方目录](https://www.minimax.io/blog)与[历史披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf)无目标日研究原件 | 受阻 | 无同期公布或作者固定原件 |
| SRC-ARXIV | [同期公告日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)与[分类回放查询](../_sources/daily-20230828/DISCOVERY.md#arxiv-与机构停点) | 已检查 | 只判断正常时隙；若出现可核例外记录，按具名事件重开 |
| SRC-LLAMA-CPP | [主线提交切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-26T16%3A00%3A00Z&until=2023-08-27T16%3A00%3A00Z)按合并/UTC 排序，核格式和消费者变更 | 已检查 | 静态阅读确定版；非整库审计、无运行验证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp GGUF v2 与加载路径修订](https://github.com/ggml-org/llama.cpp/pull/2821) | 2023-08-27 | 重要修订：对 GGUF 的字段宽度和有方向的 reader 兼容做版本化，区分制品格式与实际可执行路径；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 模型身份与可执行组成](../../../../books/part-06-ai-infrastructure/59-model-registry.md#模型-artifact-的身份必须覆盖可执行架构而不只覆盖权重)；不把本版结构宣称为跨客户端通用兼容 |
| [WizardCoder-Python-13B-V1.0](https://huggingface.co/WizardLMTeam/WizardCoder-Python-13B-V1.0/tree/219756ee7501ac2c9678507e95cca2e7bd5dae6c) | 2023-08-27 | 重要修订：同家族新制品改变可加载权重与注意力配置，不能按 34B 的文件大小比例推 KV 资源；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 模型身份](../../../../books/part-06-ai-infrastructure/59-model-registry.md#模型-artifact-的身份必须覆盖可执行架构而不只覆盖权重)；只保留确版配置和自报边界 |

## 4. 证据与知识整合

### [llama.cpp GGUF v2 与加载路径修订](https://github.com/ggml-org/llama.cpp/pull/2821)

[确版 C reader](https://github.com/ggml-org/llama.cpp/blob/d0cee0d36d5be95a0d9088b674dbb27354107221/ggml.c#L19462)与 [Python 写入器](https://github.com/ggml-org/llama.cpp/blob/d0cee0d36d5be95a0d9088b674dbb27354107221/gguf-py/gguf/gguf.py)把张量数、KV 个数、字符串长度、数组长度及张量维度等改用 64 位，但版本值、维度数量和枚举仍保留其 32 位口径。C reader 以版本字段分流读取 v1 的较窄记录，当时明确是过渡兼容；不是旧 reader 读取 v2 的保证。PR 对少量旧工件的人工试用不证明所有模型可升级，特别不从“同标签重新写出”推所有动态选择的量化张量都逐字节不变。

同日 [Falcon #2830](https://github.com/ggml-org/llama.cpp/commit/eaa13a48ff4136f01c1cdb79cacd61b67ec53095)对 Q/K 的 reshape/view 结果补连续物化，代码注明当版 CUDA RoPE 尚不支持该非连续输入；这是消费者布局适配，不改变位置编码数学或证明净加速。[#2751](https://github.com/ggml-org/llama.cpp/commit/230d46c723edf5999752e4cb67fd94edb19ef9c7)同时让 llama2.c 样例改用 GGUF、从 GGUF 或旧词表载体取 token 信息，说明转换链也是独立消费者；并非仅改文件扩展名。另核的候选差额、分支时间和排除项见来源记录，全部归入同一项目家族。

同窗 [#2810](https://github.com/ggml-org/llama.cpp/pull/2810#event-10201642172)增加分词入口的前导空白处理、区分 piece 与解码文本，并用 Python 参考生成 C++ tokenizer 测试输入。它改的是消费者的 token 边界，不能拿格式升级证明它保持所有 token 序列；其中 Falcon 测试仍注明不通过。已有 [Ch11 联合行为接口](../../../../books/part-02-model/11-tokenizer.md#tokenizer-与-checkpoint-是联合行为接口)，维持确版静态判断，不报告已通过的运行结果。不重复计分。

### [WizardCoder-Python-13B-V1.0](https://huggingface.co/WizardLMTeam/WizardCoder-Python-13B-V1.0/tree/219756ee7501ac2c9678507e95cca2e7bd5dae6c)

初始权重目录 08-27 14:17:14Z，此后公众 [PR #1](https://huggingface.co/WizardLMTeam/WizardCoder-Python-13B-V1.0/discussions/1) 于 14:40:32Z 已在同一制品仓。配置为 `CodeLlama-13b-Python-hf`、FP16、40 attention heads / 40 KV heads，索引含 403 个张量映射到三片；[前日 34B 固定发布](../27/README.md#4-证据与知识整合)对应配置是 64 / 8。不能从 13B 权重更小推 KV 成本按比例下降：每层 KV head 数本就不随参数量按同一比例变化，还需匹配层数、上下文和缓存格式。只核文件元数据，未运行推理或下载权重；同日 [模型卡](https://huggingface.co/WizardLMTeam/WizardCoder-Python-13B-V1.0/blob/8db434a6c18e4352ac50e11498d0e1936d17af1c/README.md)的 HumanEval 64.0/MBPP 55.6 为厂商自报，非与 34B 的同预算对照。

## 5. 缺口与下一步

- **本窗终态保留项：** 对 §2 受阻项仅在获得同期可日期化研究目录、作者刊载或异常 arXiv 公告原件时重开。1B/3B 当期作者项目返回访问限制；需要当期可核 commit、制品和配置才可把二者写作当窗事实，不从用户发帖或第三方编译件补全。不用于正面证据、Books 或无遗漏断言。
- **授权限制：** 混元保持暂停，未访问；未使用 Catchup。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

复取 #2821 合入时间及 C/Python 固定补丁，明确较宽字段和 v2 reader 读 v1 的单向兼容；核 Falcon 连续 Q/K、样例转换词表以及 #2810 的 tokenizer 契约变化。取 WizardCoder 13B 和 34B 确版配置、13B 首个权重提交和公共讨论时钟，核 40/40 与 64/8 的差并保留内存适用条件。已有 Ch59 制品组成和 Ch11 tokenizer 合同覆盖。抽核 arXiv 周日晚时隙与 Qwen-VL-Chat 近邻的固定分发切片；覆盖和外部限制均不超出 §2、§5。

结论：通过
