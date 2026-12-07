# Daily Research — 2024-02-04

**规范：** V3
**窗口：** 2024-02-03 ～ 2024-02-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T15:28:00+08:00

## 1. 结论

本窗确认两个 llama.cpp 候选。SYCL im2col 开放 F32 输出写回，却仍在写回前转为 half；输出 dtype 和中间精度不能合为一个结论。YaRN 修改了缩放选择器的 C 接口字段类型，不改变缩放算法。两项均通过精确版本的独立复核，未跑历史构建或数值测试，未改 Books。arXiv 实取的周六页仍是周五旧榜。表外长文量化评估已恢复可定日的原站正文，确认在本窗之外。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实解析 1,441 项有日期条目，北京日筛取 0，邻接 01-31、02-13；[Research 右近邻](https://web.archive.org/web/20240203221956id_/https://openai.com/research)为 02-03 22:19:56Z（北京次日），最晚可见日期 01-31 | 已检查 | 限 RSS 和回放所见研究索引，不外推全站 |
| SRC-ANTHROPIC | News [02-02](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)/[02-14](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news)，Research [01-31](https://web.archive.org/web/20240131175852id_/https://www.anthropic.com/research)/[02-05](https://web.archive.org/web/20240205050027id_/https://www.anthropic.com/research)；两对实读目录各自前后可见路径与日期字段一致，最新 `publishedOn` 为 01-14 22:10Z | 已检查 | 限原档可见 News/Research 目录，不推其他渠道或未保留条目 |
| SRC-GOOGLE-AI | [二月官方博客](https://research.google/blog/2024/02/)七项，近邻 02-02/02-06；[DeepMind P6](https://deepmind.google/research/publications/page/6/)夹界同日无条目；[02-07 Pubs 回放](https://web.archive.org/web/20240207043104id_/https://research.google/pubs/)首屏未列本窗日期 | 受阻 | 仅普通论文库的同期日切片缺失，不以博客代替 |
| SRC-META-AI | [02-05 Research 实际回放](https://web.archive.org/web/20240205052550id_/https://ai.meta.com/research/)为 LLaMA、NLLB 等精选，非日期顺序总表 | 受阻 | 需要 FAIR 本窗原始发布切片 |
| SRC-QWEN | [01-30 Blog 原档](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)末端现证 01-25，官方 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)与 [RSS](https://qwenlm.github.io/blog/index.xml)标 02-04，不进本窗 | 已检查 | 限官方可见博客 |
| SRC-DEEPSEEK | 近档 [02-22 主站](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)是产品首页；现行索引与同期具名主题查无可确认的 02-03 正文 | 受阻 | 缺一期正式研究目录或带可核日期的具名原稿 |
| SRC-MOONSHOT | [02-01 北京时间主站回放](https://web.archive.org/web/20240131172124id_/https://kimi.moonshot.cn/)为产品；[平台 Blog](https://platform.kimi.com/blog)未到同期 | 受阻 | 需同期技术存档 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查 | 受阻 | 仅用户授权才重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现入口与补检无可定日本窗原件；近档在 2026 | 受阻 | 需同期正式技术目录或具名正文 |
| SRC-BYTEDANCE-SEED | [2024 官方论文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)用 US 语言头读 0/20/40 三页至终点，实际 47 项，01-19/02-23 邻接；两语言博客可见项均窗外 | 受阻 | 真实页返回少于声明总数 52，余论文和旧博客项目未返回 |
| SRC-BAIDU-ERNIE | [官方千帆发布行](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)读取 2024 年 2 月段，02-02 与 02-05 夹定；技术博客旧正式存档只定位到 2025 | 受阻 | 产品发布表有边界，非完整早期技术论文档案 |
| SRC-XIAOMI-MIMO | [公司披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首次开源 MiMo 为 2025-04 | 不适用 | 限指定 MiMo 项目 |
| SRC-MINIMAX | [中文 API 最后一页](https://www.minimaxi.com/api/news?page=9&locale=zh)五项、尾部实见 2024-10-23，近档在 2026 | 受阻 | 不覆盖 02-03 当时发布 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20240203020107id_/https://arxiv.org/list/cs/new)实际读到 02-02 的 379/49/215、643 单页；[同期规则和 DataCite 切片](../_sources/daily-20240204/DISCOVERY.md#arxiv-与主线触发)一致 | 已检查 | 限常规公告和可见登记，不能从 DOI 统计排除非例行修订 |
| SRC-LLAMA-CPP | [触发后核主线](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-02&until=2024-02-04)首批 19 条跨两端，只取 4 条当窗；逐条看精确补丁 | 已检查 | 未执行历史构建和数值回归；不扫所有工单 |
| 表外：[Red Hat Developer](https://developers.redhat.com/articles/2024/02/03/how-well-do-quantized-models-handle-long-context-tasks) | [Neural Magic 原站回放](https://web.archive.org/web/20250207200544id_/https://neuralmagic.com/blog/how-well-do-quantized-models-handle-long-context-tasks/)证实所见同一 Llama 3.1/RULER 评估的原文时间为 2025-02-03 18:48:17Z（北京时间 2025-02-04） | 已检查 | 原研究确认窗外；Red Hat 页所标 2024-02-03 不能给现正文定日，不推断迁移页首发 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #5286：SYCL im2col 的 F32 输出资格](https://github.com/ggml-org/llama.cpp/pull/5286) | 2024-02-03 | 纠正原来拒收 F32 目的张量的路径，但精确版仍在内部用 half 舍入；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 数值、接口、状态验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责) |
| [llama.cpp #5285：RoPE 缩放类型字段](https://github.com/ggml-org/llama.cpp/pull/5285) | 2024-02-03 | 由 8 位改为 32 位的公共运行时字段，部署消费者需分别核接口与算法；2 + 1 + 2 = 5 | 深入完成 | 仅报告：版本限定的 C 接口改动，不改变推理位置或长度边界 |

## 4. 证据与知识整合

### [llama.cpp #5286：SYCL im2col 的 F32 输出资格](https://github.com/ggml-org/llama.cpp/pull/5286)

[a305dba8](https://github.com/ggml-org/llama.cpp/commit/a305dba8ff642e57f538f42010868fe0bc5262a1.patch)只调整 `ggml-sycl.cpp`：放开 dst 类型检查并按目的存储选 `T*`，旧 F16 路径保留。新 `T=float` 仍复用 [.convert<sycl::half>() 的源实现](https://github.com/ggml-org/llama.cpp/blob/a305dba8ff642e57f538f42010868fe0bc5262a1/ggml-sycl.cpp#L8250-L8286)，包括非 padding 值先舍入再写回；因此写回 32 位不等于恢复 32 位精度，未改变卷积数学或所有模型可用范围。现 Ch49 逐层区分了装载、构图合法和目标 dtype 数值验证；本次只补版本事实，不把反例复制进书稿。未在设备上运行此版。

### [llama.cpp #5285：RoPE 缩放类型字段](https://github.com/ggml-org/llama.cpp/pull/5285)

[1ec3332a](https://github.com/ggml-org/llama.cpp/commit/1ec3332ade60aeb1494ace2211cf1a966db6d770.patch)将 `llama_context_params.rope_scaling_type` 从 `int8_t` 改为 `int32_t`，相应修改判断函数与内部字段；`none`、`linear`、`yarn` 名称和位置算法未被修改。应核消费者使用的头文件、编译器布局以及实际参数传递，不能由类型变动推出固定 ABI offset 或全量兼容，也不从 alignment 说明推导吞吐收益。Ch13 仍负责位置机制，本次只留历史接口事实。

其余两条主线是构造简化和 README 项目链接；定点工单和开放 PR 在这个日报仅作查找出发点。[逐项来源记录](../_sources/daily-20240204/DISCOVERY.md)保留初查和停止点，[独立回执](../_sources/daily-20240204/INDEPENDENT.md)补实表外评估原站的 2025 年日期。正文与 Red Hat 页面日期的冲突不作为本窗证据。

## 5. 缺口与下一步

本窗终态保留项：Google 普通论文库、FAIR、DeepSeek、Kimi、Z.ai、ERNIE 的早期技术目录及 MiniMax，只在取得可定位 2024-02-03 的原始索引或具名可定日正文后，定点重开对应 §2 行。Seed 只在缺失论文/博客实体恢复后筛其是否落窗，不重扫已读 47 篇。arXiv 只凭可定日的非例行公告或具名版本补入，不再扫描旧榜。以上不用于正面证据、Books 或无遗漏断言。混元仅用户授权后重开，不计外部缺档。

窗口外单列：Neural Magic 原站已确认所见长文量化评估属于北京时间 2025-02-04，不再等待这一原件或把该研究列为本窗缺口；不补跑其他日期。

## 6. 复核

复核者：Aquinas（非本日报作者）。

结论：通过

[独立复核回执](../_sources/daily-20240204/INDEPENDENT.md)覆盖 14 个每日源、触发的 llama.cpp 主线及表外条目。两项入选和两项主线排除已核精确版本；Books 分别为已有覆盖、仅报告，未修改。已回填 OpenAI 右近邻、Anthropic 夹窗目录和 Neural Magic 原文归属，保留其他实际缺口，不作全覆盖断言。V3 格式与一致性校验通过，不替代语义复核。
