# Daily Research — 2024-01-22

**规范：** V3
**窗口：** 2024-01-21 ～ 2024-01-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T16:35:00+08:00

## 1. 结论

四项候选分别给出量化校准和 PPL 回归解耦、候选评分与自由生成任务分开、模型转换的词表与映射约束，以及低比特格式的行宽与承载成本须同时判断的例子。前三项来自当窗主线，最后一项是公开提案，不是已部署量化类型目录。未重跑历史构建或评测；两项已有章节覆盖，两项仅报告，不改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [原始 RSS](https://openai.com/news/rss.xml)换北京时间，本窗邻近 01-16 与 01-25；[01-21 03:26:55Z Research 原档](https://web.archive.org/web/20240121032655id_/https://openai.com/research)实返 336,199 B，前列可见研究属 2023 年 | 已检查 | 仅 RSS 和当窗 Research 索引可见面 |
| SRC-ANTHROPIC | [01-19 Research 回放](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)为较早可见目录 | 受阻 | 缺当日 Research/News 主线切片 |
| SRC-GOOGLE-AI | [Google 论文库当窗回放](https://web.archive.org/web/20240121034215id_/https://research.google/pubs/)共 15 个可读详情路径，没有按日字段；另核[DeepMind 索引 P7](https://deepmind.google/research/publications/page/7/)和[月博客近邻](https://research.google/blog/2024/01/) | 受阻 | 普通论文库不能按日复查，并非无论文 |
| SRC-META-AI | [01-19 Research 原档](https://web.archive.org/web/20240119022346id_/https://ai.meta.com/research/)为策展，工程博客只作补检 | 受阻 | 缺同期可定日的 FAIR 目录 |
| SRC-QWEN | [博客末页](https://qwenlm.github.io/page/9/)夹本窗，[两仓本日查询](../_sources/daily-20240122/DISCOVERY.md#每日来源补查)空 | 已检查 | 限可见目录和所查仓 |
| SRC-DEEPSEEK | [LLM、MoE 项目本日查询](../_sources/daily-20240122/DISCOVERY.md#每日来源补查)均空 | 受阻 | 缺机构同期研究发布目录 |
| SRC-MOONSHOT | [Kimi 01-18 原样档](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)只有前端壳 | 受阻 | 缺同期公告或技术正文 |
| SRC-TENCENT-HUNYUAN | 按授权暂停不查 | 受阻 | 只在用户恢复后继续 |
| SRC-ZAI | [当前 Research 与 ChatGLM3 窗内提交](../_sources/daily-20240122/DISCOVERY.md#每日来源补查)；后者为空 | 受阻 | 项目记录不覆盖同期研究目录 |
| SRC-BYTEDANCE-SEED | [官方年度目录实返切片](../_sources/daily-20240122/DISCOVERY.md#每日来源补查)，可见无本窗项，论文 US 47/52 | 受阻 | 声明与实际实体不同 |
| SRC-BAIDU-ERNIE | [千帆官方一月条目与单仓记录](../_sources/daily-20240122/DISCOVERY.md#每日来源补查)，产品表邻 01-19、01-25 | 受阻 | 缺同期独立技术档 |
| SRC-XIAOMI-MIMO | [公司原始披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)的首次开源时间 2025-04 | 不适用 | 无 |
| SRC-MINIMAX | [中文接口末页](https://www.minimaxi.com/api/news?page=9&locale=zh)最早 2024-10-23 | 受阻 | 无同期技术发布档 |
| SRC-ARXIV | [周日 05:03/12:03 和两侧日标](../_sources/daily-20240122/DISCOVERY.md)，窗内同一 01-19 原榜、580 个唯一项；[登记和 OAI 定点核查](../_sources/daily-20240122/INDEPENDENT.md#来源边界与排除)未见新增例行公告 | 已检查 | OAI 返回一条旧稿维护记录；不推非例行稿无发布 |
| SRC-LLAMA-CPP | [精确当窗主线及提案](../_sources/daily-20240122/DISCOVERY.md#项目窗口与候选)；五个主线 SHA 和量化具名讨论 | 已检查 | #5060 原始 PR 独立公开时间待恢复，不据主线切片倒填；未跑历史硬件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #5041：转换器映射纠错](https://github.com/ggml-org/llama.cpp/pull/5041) | 2024-01-21 | 把 GGML 转 GGUF 词表加载接回组合入口，且明确量化尺度映射失败路径；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 格式转换与在线交接](../../../../books/part-04-training-system/35-checkpoint.md#格式转换与在线交接让目标消费者接收到同一候选)，权重、词表和元数据须配对验收 |
| [llama.cpp #5047：单答案选择题量化评测](https://github.com/ggml-org/llama.cpp/pull/5047) | 2024-01-21 | 共享候选序列的最长共同前缀，以剩余 suffix 的 token logprob 均值判 MC1，不是自由生成；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 选择题与自由生成的协议边界](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#抽取答案语义匹配与再次求解是不同协议) |
| [llama.cpp #5050：分离 imatrix 与 PPL](https://github.com/ggml-org/llama.cpp/commit/726c0fa9a2da976e9c5d5c51e185d9dd453fc9e5) | 2024-01-21 | 校准主前向保留，可不收集离线困惑度历史，多批才复制 PPL logits；2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史标志位与内存复制路径，不等离线或服务加速 |
| [llama.cpp #5063：量化格式的行宽和维护成本](https://github.com/ggml-org/llama.cpp/discussions/5063) | 2024-01-21 | 公开讨论区分 super-block 标度、按行标度和实际可承载形状；2 + 1 + 2 = 5 | 标准完成 | 仅报告：理论宽度与工程选型讨论，未交付生产格式或同条件基准 |

## 4. 证据与知识整合

### [llama.cpp #5041：转换器映射纠错](https://github.com/ggml-org/llama.cpp/pull/5041)

[真实合入补丁](https://github.com/ggml-org/llama.cpp/commit/b43ebde3b0ccbc42d9dd782b32e2fd8eb35b43b5.patch)中，旧格式转换不再分别写死词表和 special vocab 入口，而使用 `VocabFactory` 组合返回两份资产；特殊项仍传 model metadata dir，代码仍标注此处如何遵循 `--vocab-dir` 的疑问。HF 路径只在名称映射非空时对 scales 重命名，未定位名称交原失败分支，不是给所有缺名称补默认值。多数其它改动是类型和代码布局，未重跑转换、实际 token id、输出 logits。Ch35 已把 tokenizer、配置与权重作为部署契约，无需改书。

### [llama.cpp #5047：单答案选择题量化评测](https://github.com/ggml-org/llama.cpp/pull/5047)

[精确补丁](https://github.com/ggml-org/llama.cpp/commit/7dcbe39d36b76389f6c5cd3b151928472b7e22ff.patch)先对题目与每个候选的拼接整体分词，再求各 token 序列最长共同前缀。用其末位的 logits 得到各 suffix 首 token 的 logprob，再累加后续条件 logprob、除以剩余 suffix 长度；选均值最高者，用 MC1 标签判，未执行 MC2 评分。共享前缀是执行优化；对未共享后缀做长度归一才是评分口径，不等完整答案序列概率，也不衡量自由生成。未验词表、任意候选边界或不同模型排名。Ch66 已区分候选任务与自由作答协议。

### [llama.cpp #5050：分离 imatrix 与 PPL](https://github.com/ggml-org/llama.cpp/commit/726c0fa9a2da976e9c5d5c51e185d9dd453fc9e5)

[主线补丁](https://github.com/ggml-org/llama.cpp/commit/726c0fa9a2da976e9c5d5c51e185d9dd453fc9e5.patch)默认计算 PPL，可通过 `--no-ppl` 跳过工具的 logits 历史与 NLL 统计；校准 decode 和回调仍执行。不等于模型内部不再产生 logits。开启 PPL 时，多批复制 logits、单批用上下文指针；[同版源码](https://github.com/ggml-org/llama.cpp/blob/726c0fa9a2da976e9c5d5c51e185d9dd453fc9e5/examples/imatrix/imatrix.cpp#L293-L336)中外层 `reserve` 被循环内同名向量遮蔽，不能据此认定多批已复用分配。未实测量化质量、imatrix 位级等同或在线收益。

### [llama.cpp #5063：量化格式的行宽和维护成本](https://github.com/ggml-org/llama.cpp/discussions/5063)

根帖的第一组例子以行级浮点 scale 替换 256 元素 super-block 的浮点 scale，讨论如何纳入列数不整除 256 的权重形状。这会改变尺度元数据与误差取舍，不代表没有其它块布局或打包约束。另提非线性量化和行级 k-means，但根帖只有私仓实验和零散数值，没有可复核的同设定质量基准或正式实现。只采选格式前须核实际 tensor shape、位宽元数据和后端，不认无损，不认证 Qwen-14B 已通过新格式，也不以后续评论回填本窗证据。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言：

- 各机构缺档仍按[实际停止范围](../_sources/daily-20240122/DISCOVERY.md#每日来源补查)定点重开：须有可按日列举的同期技术目录或具名原件；Seed 须补未返回实体及可核公开日期。腾讯混元仅用户授权恢复后重开。
- #5060 的公开 API 响应为配额 403，当窗五个主线 SHA 无该合入；不是“本日未公开”的证明。只有正常可访问的官方 PR/Release 时戳与实质版本差分齐备才重开；未绕过限额。

## 6. 复核

复核者：Aquinas（非作者）

结论：通过

对照 14 个每日来源和实际触发的 llama.cpp 停止范围，重取两份 arXiv 原榜，定点区分 OAI 维护日和公开日；抽核机构原件，补 OpenAI Research 当窗索引。四项候选全部按精确补丁或根帖核验，复核 #5051/#5054 及原始 #5060 配额响应，保留后者隔离。已收窄 #5047 的 MC1 和后缀评分边界、#5050 的显式统计与多批分配边界。两项 Books 已有覆盖、两项仅报告；未写书、未跑历史构建或基准。详见[独立回执](../_sources/daily-20240122/INDEPENDENT.md)。

机器校验：V3 通过。
