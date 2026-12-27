# Daily Research — 2023-03-12

**规范：** V3
**窗口：** 2023-03-11 ～ 2023-03-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:05:27+08:00

## 1. 结论

本窗找到并验收一个工程发布家族：llama.cpp 初次公开，让 LLaMA-7B 的低比特 CPU 执行成为可检查的实现。当天很快出现 RoPE 修正、更多模型分片支持与 Q4_0 格式变化。真正值得保留的约束是：低位权重文件的名义位宽不能代替运行时实际执行路径，文件布局变化还要同步转换器、加载器与算子。现有 Books 已覆盖这些约束，本次不改书。机构历史目录缺口不当作零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 实读 1,492 条，公开日精确裁本窗 0；GPT-4 具名原发在窗外 | 已检查 | 只覆盖现 RSS 回填 |
| SRC-ANTHROPIC | Research 同窗归档索引空，[Claude 具名原发](https://www.anthropic.com/news/introducing-claude)03-14 | 受阻 | 无同窗可读研究题录 |
| SRC-GOOGLE-AI | [定窗 Atom 原件](https://blog.research.google/feeds/posts/default?published-min=2023-03-10T16%3A00%3A00Z&published-max=2023-03-11T16%3A00%3A00Z&max-results=50)1 条：PaLM-E 后发说明，同核心原稿已于较早公告公开；Pubs/DeepMind 同窗存档索引空 | 受阻 | Blog 原件可读，不替同期 Pubs 与 DeepMind 目录 |
| SRC-META-AI | [Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-10T16%3A00%3A00Z&before=2023-03-11T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)实返空，LLaMA 02-24 原发，旧 FAIR 同窗存档索引空 | 受阻 | 没有同期 FAIR 目录 |
| SRC-QWEN | [目标模型官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11 | 不适用 | 仅该项目路线 |
| SRC-DEEPSEEK | [现组织记录](https://api.github.com/orgs/deepseek-ai)10-18 创建，不代替历史 Research | 受阻 | 缺当时官网正文或具名发布 |
| SRC-MOONSHOT | [Kimi 项目组织](https://api.github.com/orgs/MoonshotAI)03-28 才创建 | 不适用 | 不外推个人研究 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复后重开 |
| SRC-ZAI | 现 Research 没有同期日期题录；有界 GLM-130B 仓实返空；具名 ChatGLM-130B 在窗外 | 受阻 | 仅关闭具名仓线索 |
| SRC-BYTEDANCE-SEED | [当前 2023 年目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类别终页为零 | 已检查 | 限现目录回填范围 |
| SRC-BAIDU-ERNIE | ERNIE develop 有界查询实返空，现 Blog 无同期研究题录 | 受阻 | 缺同期原始题录或具名发布 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首代 MiMo 为 2025 年 4 月 | 不适用 | 仅 MiMo 路线 |
| SRC-MINIMAX | [当前 Blog](https://www.minimax.io/blog)可读；同窗官方域的机制/日期补检未恢复研究正文 | 受阻 | 缺同期技术题录或具名原件 |
| SRC-ARXIV | [实读同窗三镜像](../_sources/daily-20230312/DISCOVERY.md#arxiv-原件)均显示 03-10 原榜 #1–529，三分段相同；日历无例行公告，定窗登记为零 | 已检查 | 不能排除未恢复的具名非例行事件 |
| SRC-LLAMA-CPP | [精确快照、原事件与提交祖先](../_sources/daily-20230312/DISCOVERY.md#llamacpp触发的工程发布)，初次公开与本窗两项实质修订为一个家族 | 已检查 | 仅早期代码与发布记录，没有补成实机通用结论 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp 初次公开及同日修订](https://github.com/ggml-org/llama.cpp/commit/26c084662903ddaca19bef982831bfb0856e8257) | 2023-03-11 | 本地 CPU 消费低比特 LLaMA 制品，且同版可选择不同计算路径；2+2+2=6 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [第49章：粒度与校准](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算) |

## 4. 证据与知识整合

### [llama.cpp 初次公开及同日修订](https://github.com/ggml-org/llama.cpp/commit/26c084662903ddaca19bef982831bfb0856e8257)

初版将权重离线转为 GGML，再用 CPU 执行；在 Q4_0 中一组 32 值用 16 bytes 存码、4 bytes 存 scale，约 5 bits/值，尚未计其它张量、KV、临时空间或文件头。对应矩阵操作可以先临时量化输入再点积，也可按布局和形状先解码权重交给浮点 BLAS。区别是存储空间减小与计算在哪种数值域执行，不是把整个模型改成原生 INT4。README 的 Apple Silicon 7B 示例只有一项自测，无等条件 FP16、质量或并发对照。

同日 [70bc0b8](https://github.com/ggml-org/llama.cpp/commit/70bc0b8b15b98dca23b28f0c8f5e34b27e424cda)修正 RoPE 维度并同时改采样；[007a8f6](https://github.com/ggml-org/llama.cpp/commit/007a8f6f459c6eb56678fdee4c09219ddb85b640)改 Q4_0 packing 及相关消费者，还按张量轴装入多分片。不能把当日后续能力当初版能力，也不承诺格式自动兼容、推理质量不降或任意模型同样可运行。未实机复现。

第49章已显式推导含 metadata 的实际位宽，并在[格式字段与分组缩放](../../../../books/part-05-inference-system/49-tensorrt-llm.md#格式字段与分组缩放必须有共同消费者)和[低比特表示](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)中建立制品合同与计算路径的区别。本例的新增证据是历史实现与同日版本分界，不改现有选型原则，不写书。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- Anthropic Research、Google Pubs/DeepMind、FAIR、DeepSeek、Z.ai、ERNIE 和 MiniMax 的同窗研究原件未恢复；各源实际查找边界见[发现记录](../_sources/daily-20230312/DISCOVERY.md#机构来源与排除)，仅新得可读同期目录或具名且可定位到同版本的正式首发才重开对应来源。腾讯混元保持暂停。
- arXiv 未见具名非例行信号；获得实际公告或同版本公开记录时，只重开对应事件，不扩成邻日重扫。

## 6. 复核

复核者：Zeno（本日非作者）

结论：通过

[独立记录](../_sources/daily-20230312/FINAL_INDEPENDENT.md)复算三份旧榜和 GitHub 公开事件，对读早期代码、同日更正及 Books 原论点，核对 PaLM-E 去重和机构缺口。V3 机械校验通过，未做实机复现。
