# Daily Research — 2024-01-08

**规范：** V3
**窗口：** 2024-01-07 ～ 2024-01-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T16:16:30+08:00

## 1. 结论

本窗发现四项工程候选：输出计数绑定采样状态实际接受的 token，而非下一轮调度；GQA 不再被这八条构图路径的 MHA 等宽假设拦截；同一整型点积实现仍受设备族编译目标约束；Mixtral 量化对照须保留参考精度和任务条件。前两项已有章节覆盖，后两项仅作历史记录，不改 Books。周日 arXiv 原件仍是周五旧榜，不重复计新论文。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [公开 News RSS](https://openai.com/news/rss.xml)逐项换北京时间，01-04 和 01-08 间无当窗项；[01-07 10:20:20Z Research 原档](https://web.archive.org/web/20240107102020id_/https://openai.com/research)解压 334,778 B，前列可核标题为上年研究 | 已检查 | 只限 RSS 和当时 Research 索引可见面 |
| SRC-ANTHROPIC | [01-19 Research 原档](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)的可见专业研究字段无本窗项 | 受阻 | 同期逐日研究/公告目录 |
| SRC-GOOGLE-AI | [论文库窗内回放](https://web.archive.org/web/20240106160722id_/https://research.google/pubs/)解压 175,470 B，有 15 张可定位详情的论文卡但无逐日字段；[DeepMind P7](https://deepmind.google/research/publications/page/7/)邻 01-04、01-10，[一月 Blog](https://research.google/blog/2024/01/)最早 01-08 | 受阻 | 普通论文库缺可按日定时的历史切片；索引卡不等新贡献 |
| SRC-META-AI | [01-02 Research 原档](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)是精选入口；[一月工程博客](https://engineering.fb.com/2024/01/)所见最早 01-11 | 受阻 | Meta/FAIR 可定日技术研究切片 |
| SRC-QWEN | [官方博客末段](https://qwenlm.github.io/page/9/)与[两个项目的当窗接口](../_sources/daily-20240108/DISCOVERY.md#当窗定点补检)，两个仓各为空 | 已检查 | 仅可见目录与所查项目，不是其它渠道的覆盖证明 |
| SRC-DEEPSEEK | [DeepSeek-LLM 当窗接口](../_sources/daily-20240108/DISCOVERY.md#当窗定点补检)返空；原榜没有本窗新例行公告 | 受阻 | 缺独立同期技术公告清单 |
| SRC-MOONSHOT | [01-18 Kimi 原档](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)是前端壳；现官方平台博客未到目标窗 | 受阻 | 同期技术目录或具名正文 |
| SRC-TENCENT-HUNYUAN | 依用户要求暂停，未查 | 受阻 | 用户授权恢复才重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)为当前页；[ChatGLM3 #710](https://github.com/zai-org/ChatGLM3/pull/710)本窗合入但只修示例 | 受阻 | 官方同期目录不足，项目事件不填补 |
| SRC-BYTEDANCE-SEED | [公开论文和博客接口至末页](../_sources/daily-20240108/DISCOVERY.md#当窗定点补检)，US 实返 47/52 篇，最早 01-19；可见博客均窗外 | 受阻 | 实体相对声明数量有缺 |
| SRC-BAIDU-ERNIE | [千帆官方变更表及 ERNIE 当窗接口](../_sources/daily-20240108/DISCOVERY.md#当窗定点补检)，技术仓无提交 | 受阻 | 产品表不代同期技术档 |
| SRC-XIAOMI-MIMO | [公司官方披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首次开源为 2025 年 4 月 | 不适用 | 无 |
| SRC-MINIMAX | [中文新闻接口末页](https://www.minimaxi.com/api/news?page=9&locale=zh)最早 2024-10-23 | 受阻 | 缺目标日技术目录 |
| SRC-ARXIV | [窗内两份原榜、DataCite/OAI 和后一日边界](../_sources/daily-20240108/DISCOVERY.md)，仍是 01-05 的 206 New / 27 Cross / 168 Replace，实际比较了 ID 和题摘 | 已检查 | 例行 CS 旧榜不支持任何非例行公开的零断言 |
| SRC-LLAMA-CPP | [主线当窗七条及上游提交](../_sources/daily-20240108/DISCOVERY.md#触发的工程与表外筛选) | 已检查 | 静态审阅，无历史构建或设备运行测试 |
| 表外：[Mixtral 量化工程对照](https://github.com/ggml-org/llama.cpp/discussions/4800) | 根贴的 UTC 时间换算落窗；阅读原表，不审后续评论为当窗 | 已检查 | 权重首次公开时间单独未定；不据此入选 artifact 事件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #4798：输出计数与停止边界](https://github.com/ggml-org/llama.cpp/pull/4798) | 2024-01-07 | 以 sampling state 接受的 token 更新 slot 计数，区分无上限配置与计算后的剩余额度；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-DECODE` [Ch44 停止与恢复信号的执行边界](../../../../books/part-05-inference-system/44-decode.md#停止与恢复信号的执行边界) |
| [llama.cpp #4796：取消 GQA 等宽假设](https://github.com/ggml-org/llama.cpp/pull/4796) | 2024-01-07 | 解除八条构图路径对投影后 KV 总宽的 MHA 限制，保留单头条件；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 的 GQA shape](../../../../books/part-02-model/15-multi-head-attention.md#mhamqagqa-为什么出现) |
| [llama.cpp #4787：ggml 的 RDNA3 点积派发](https://github.com/ggml-org/llama.cpp/pull/4787) | 2024-01-07 | 将同一整型点积 intrinsic 的编译分支从单一目标改为设备族；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体源码及目标覆盖变化，不改跨后端核验原则 |
| [Mixtral 量化：以 INT8 为参考的受限评测](https://github.com/ggml-org/llama.cpp/discussions/4800) | 2024-01-07 | 同基础模型同一 Wikitext 场景报告旧与新量化的相对退化，暴露高精度参照缺失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部制品对照，未证 FP16 近似或同质量服务收益 |

## 4. 证据与知识整合

### [llama.cpp #4798：输出计数与停止边界](https://github.com/ggml-org/llama.cpp/pull/4798)

[精确补丁](https://github.com/ggml-org/llama.cpp/commit/67984921a70a7e680a24494aeb7575a66e90685d.patch)显示旧代码在旧 token 排入下一 batch 时增加 `n_decoded`，只在计数大于 2 时查限；新逻辑在当前 sample 被 sampling state 接受后计数。请求与全局配置都为 -1 才走无上限分支，有限配置的计算余额必须大于零。[同版代码](https://github.com/ggml-org/llama.cpp/blob/67984921a70a7e680a24494aeb7575a66e90685d/examples/server/server.cpp#L1096-L1124)仍可先处理停止字串和流式发送，再判是否有剩余及 EOS；采样计数不是已交付计数，也不是采样前拦住零预算的保证。未跑历史测试；Ch44 已分别约束预算、交付与停止。

### [llama.cpp #4796：取消 GQA 等宽假设](https://github.com/ggml-org/llama.cpp/pull/4796)

[合入补丁](https://github.com/ggml-org/llama.cpp/commit/3c36213df850a2353e95572b3636797c79b7c815.patch)删八处 KV 总宽必须等于 hidden width 的断言，邻行仍要求 K 与 V 的单头宽度相等。此版本既有 shape 路径能表达少于 Q 的 KV heads，允许兼容的权重通过旧假设，不代表新增 GQA 算法、任意模型网格或性能保证。Ch15 已以 KV head 数决定总宽，保留原论证。

### [llama.cpp #4787：ggml 的 RDNA3 点积派发](https://github.com/ggml-org/llama.cpp/pull/4787)

[补丁](https://github.com/ggml-org/llama.cpp/commit/63ee677efd92060b14894b984597c62e3742b8da.patch)只改 `ggml-cuda.cu` 的 AMD 构建条件；[同提交代码](https://github.com/ggml-org/llama.cpp/blob/63ee677efd92060b14894b984597c62e3742b8da/ggml-cuda.cu#L145-L150)列宏覆盖 gfx1100–1103 和 gfx1150/1151。进入同一 intrinsic 分支不等编译器、驱动或设备上的实测正确性，未见吞吐对照；只留版本事实，不修改章节。

### [Mixtral 量化：以 INT8 为参考的受限评测](https://github.com/ggml-org/llama.cpp/discussions/4800)

根贴只用基础 Mixtral-8x7B、Wikitext、context 512，以 INT8 PPL 4.1049 作相对退化分母。Q2_K 旧/新 PPL 为 7.4660/5.0576，分别相对该 INT8 参考为 +81.9%/+23.2%。这是作者的一组测量；未跑 FP16，未配平同字节预算或线上性能，不外推到 instruct、知识行为、较长 prompt、设备吞吐或 SLO。没有把相关旧讨论、权重对象或后续评论另计贡献。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言：

- §2 机构缺档分别按[实际停止范围](../_sources/daily-20240108/DISCOVERY.md#当窗定点补检)定点重开：须有可按日列举的同期研究/技术公告或具名原件；Seed 须补未返实体及其可核公开日期，不能以分页已终止代替。尚无具体额外 arXiv 材料；如有同期非例行公告，单独核其身份和时间。混元只在用户授权后重开。
- Mixtral 权重制品首发未定：只在取得宿主可见性记录或能绑定精确权重树的同期公开档后重开制品事件；当前采用的只是有原始时间戳的独立工程对照。

窗外：#4773 的原 PR 与合入分别在 01-04 和北京时间 01-08；不从相邻窗口搬入。

## 6. 复核

复核者：Aquinas（非作者）

结论：通过

逐项核 14 个每日来源、已触发的 llama.cpp 与具名表外事件的停止条件；重取 arXiv 早/右缘原件、登记和 OAI，抽核机构原件，补实 OpenAI Research 与 Google 论文库可见边界。四项候选全部按精确原件核对，另查主线四项排除、ChatGLM3 #710 和跨窗 #4773；已在 §4 纠正 #4798 计数与送达的边界。两项 Books 已有覆盖、两项仅报告，无必要写入。无历史设备回归或全站无漏保证。详见[独立回执](../_sources/daily-20240108/INDEPENDENT.md)。

机器校验：V3 通过。
