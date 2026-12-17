# 2023-08-28 Daily：来源与停点

来源窗北京 `[08-27 00:00, 08-28 00:00)`，UTC `[08-26 16:00, 08-27 16:00)`，美东 `[08-26 12:00, 08-27 12:00)`。只写本日 README 和来源，混元暂停，不用 Catchup。

## arXiv 与机构停点

- 依 [2023 年同期官方日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)，该 UTC 窗不含正常公告时隙，美东周日 20:00 换算北京 08-28 08:00。Wayback exact CDX 对 `arxiv.org/list/cs/{new,recent}`、CL/CV recent 及 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的 new 查询，使用 `20230826160000..20230827155959`、HTTP 200 过滤，均返回空 JSON。空回放只证明不可取，不是无公告证明。具名核 [Code Llama](https://arxiv.org/abs/2308.12950v1)早于本窗的 [08-25 真实公告 CS #278](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new#item278)，不以 [后加第三方 Paper 页](https://huggingface.co/papers/2308.12950)的讨论日重列。
- OpenAI RSS 1470 条日期，最近命中 08-24 15:00 和 08-28 15:00 北京；Meta 出版第 24 页标 08-24、08-25、08-30；Google 八月博客近邻 08-25、08-28，DeepMind 新闻近邻 RT-2 与 SynthID。Anthropic 现代 Research 嵌入 08-08 研究说明，当前栏目不替 2023 细档。上述是有限相邻边界，不称整网无发布。
- Seed `x-tt-locale: US`，`publish_year=2023,count=20,page_token=0`，论文 11 且无下一页，MagicEdit 条目北京 08-28；博客 0 且无下一页。Qwen 两制品的可见 main 在 08-25 与 08-28 间无提交：Chat 最近前项 `548275c8`、后项 `ef917c89`；基座最近前项 `19a0f758`、后项 `a09908e9`。百度平台 2023-08 正确表块的末项是 08-25 训练适配；现研究档不够定日。DeepSeek 作者制品最早可见 10-23 UTC；Kimi Blog 末项 2024-05-29；智谱与 MiniMax 当前入口无本窗日期原件。

## llama.cpp 确版事件

- GitHub 日期过滤页面返回有窗外项，只按提交元数据和实际 PR 事件筛。北京 08-27 18:19:54 的 GGUF v2 [确版](https://github.com/ggml-org/llama.cpp/commit/d0cee0d36d5be95a0d9088b674dbb27354107221)使用 C reader 对 v1 的临时分支。C 头部将 `n_kv/n_tensors` 改 64 位，仍取 32 位版本字段；字符串、数组长度、tensor dimensions 同样按版本读。对照 C 与 Python writer，不给 v1 reader 兼容 v2 或格式迁移完全无损背书。
- 北京 21:40:48 的 [Falcon #2830](https://github.com/ggml-org/llama.cpp/pull/2830)用 K/Q 连续拷贝适配当版 CUDA RoPE。北京 22:13:31 的 [#2751](https://github.com/ggml-org/llama.cpp/pull/2751)改的是样例转换链的输入词表与输出 GGUF，不作所有生成质量无损结论。
- 同一家族的邻近样本：[#2810](https://patch-diff.githubusercontent.com/raw/ggml-org/llama.cpp/pull/2810.patch)更改 tokenizer 空白/BOS 的入口语义并增加 SentencePiece 参照测试；[#2831](https://patch-diff.githubusercontent.com/raw/ggml-org/llama.cpp/pull/2831.patch)扫描字符串同时构造结果、避免反复原地替换，两者不能用同一个 tokenizer 缓解或全流程加速概括。[#2802](https://patch-diff.githubusercontent.com/raw/ggml-org/llama.cpp/pull/2802.patch)新增 detokenize HTTP 端点；[#2816](https://patch-diff.githubusercontent.com/raw/ggml-org/llama.cpp/pull/2816.patch)按 Falcon 权重角色调整混合 K-quant 选择；[#2650](https://github.com/ggml-org/llama.cpp/pull/2650)为 LoRA CI 用例。只给家族补对照，不按小 PR 拆多份机制或宣称测试通过。
- [MPI 线程约束](https://github.com/ggml-org/llama.cpp/commit/c10704d01e21e3dbe4d6ca1026ebff85349dd239)18:55:41+03:00 等于北京 23:55:41，属于本窗的主线修订但非可证的当日二进制发布；不把断言当并行策略。[GGUF 字符串终止符纠正 #2839](https://github.com/ggml-org/llama.cpp/commit/103cfafc774f6feb3172b5d4d39681c965b17eba)21:50:22+03:00 即北京翌日 02:50:22，另一天再判断其实际影响。

## WizardCoder 13B 确版与窄排除

- [提交 API](https://huggingface.co/api/models/WizardLMTeam/WizardCoder-Python-13B-V1.0/commits/main)的空仓初次为 08-26 04:59:34Z，不等于有权重；`219756ee7501ac2c9678507e95cca2e7bd5dae6c` 08-27 14:17:14Z 可核为首个 release， [公开 PR #1 API](https://huggingface.co/api/models/WizardLMTeam/WizardCoder-Python-13B-V1.0/discussions/1) 14:40:32Z，两者都在北京 08-27，分辨日期不宣称精确公开时点。
- [初始索引](https://huggingface.co/WizardLMTeam/WizardCoder-Python-13B-V1.0/blob/219756ee7501ac2c9678507e95cca2e7bd5dae6c/pytorch_model.bin.index.json)的 403 映射使用三片、张量合计 26,031,754,240 字节。[配置](https://huggingface.co/WizardLMTeam/WizardCoder-Python-13B-V1.0/blob/219756ee7501ac2c9678507e95cca2e7bd5dae6c/config.json)保 40 层、40 attention/KV heads、上下文配置 16384，仅消费身份和结构；不据此授时延、实测容量或 34B 的训练质量。
- [13B 第三方 GGUF 版本史](https://huggingface.co/TheBloke/WizardCoder-Python-13B-V1.0-GGUF/commits/main)从 08-27 17:46:41Z 才创建，已在北京 08-28。34B 的 [GPTQ 转包](https://huggingface.co/TheBloke/WizardCoder-Python-34B-V1.0-GPTQ/commits/main)的分片初传批次则在北京 08-27，不是新的训练机制、原创模型或同条件精度评测。1B/3B 线索的作者源返回 401，社区发帖不充当权重原件；只留重开条件。
