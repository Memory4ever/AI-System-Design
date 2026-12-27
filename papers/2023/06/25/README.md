# Daily Research — 2023-06-25

**规范：** V3
**窗口：** 2023-06-24 ～ 2023-06-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T20:54:00+08:00

## 1. 结论

本窗实取的 arXiv 仍是 06-23 旧公告，登记补检为零。唯一候选是 WebGLM 可选首段搜索实现：统一返回类型未统一内容，且旧服务凭据仍会在选路前被导入检查。已独立复核，仅报告、无 Books 改动。ChatGLM2 的作者公布与首次可见权重历史均不落本窗，不混为一个智谱事件。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,481 个日期以本窗重滤为零，最近两侧为 06-13 API 和 06-28 London；Research 精确窗 CDX 返回空。 | 已检查 | 仅限可枚举发布与实际路径，不推历史全集。 |
| SRC-ANTHROPIC | Research 精确 CDX 返回空；[旧官方 News 原页](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)重取可读，`publishedOn` 六月仅见 13/29 的边界。 | 受阻 | 缺同期可按日裁的 Research 原件；News 不能补成研究全集。 |
| SRC-GOOGLE-AI | [Google Research 六月档](https://research.google/blog/2023/06/)实取两页 12+4，邻接 06-23 HALP 与 06-27 prefix conditioning；[DeepMind 官方历史新闻](https://deepmind.google/blog/page/11/)以 RoboCat 和 07-11 技术/政策原页夹界。 | 受阻 | 两家 Publications 精确 CDX 为空；HALP 是既有视频 CDN 论文的技术转述，不作本窗候选。 |
| SRC-META-AI | [FAIR 首份](https://web.archive.org/web/20230623234140id_/https://research.facebook.com/)、[00:47Z](https://web.archive.org/web/20230624004739/https://research.facebook.com/)和[03:25Z](https://web.archive.org/web/20230624032540id_/https://research.facebook.com/)的 6 张卡同序，分别是早期动画、多人互动、检索、磁盘预测、点云和手姿；不把策展当公开。 | 受阻 | 末份快照超时，旧 AI Publications 精确入口重试 TLS；待具日原目录或作者事件。 |
| SRC-QWEN | 旧博客 CDX 请求失败；Qwen 与 Qwen-VL main 日期过滤两份原始 payload 无提交。 | 受阻 | 需可裁到本窗的官方档或具日原件。 |
| SRC-DEEPSEEK | 官方根 CDX 连接失败，DeepSeek-Coder main 日期过滤无提交。 | 受阻 | 仓库切片不是早期目录，缺同期日期限定原件。 |
| SRC-MOONSHOT | Kimi Blog 精确档连接失败，官方 `.github` main 与作者站 master 日期过滤无提交。 | 受阻 | 需同期技术发布页及日期。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，无访问。 | 受阻 | 只有授权恢复后重开。 |
| SRC-ZAI | Research 同窗 CDX 未取到响应；ChatGLM 与 ChatGLM2 main 网页过滤均为空，但 WebGLM 有确切作者实现和标日；ChatGLM2 首批权重记录见 §5 窗外项。 | 受阻 | WebGLM 具名路径已取得。旧 Research 目录仍缺，不拿两仓日期筛证全集。 |
| SRC-BYTEDANCE-SEED | Public Papers 精确 CDX 空，Blog 精确入口失败；官站英语 2023 API 的两页 10+1 末页无 token，06-13/08-28 邻接，Blog 年筛 0。 | 受阻 | 目录日期只描述当前回填结果，需同期技术目录或具日原件。 |
| SRC-BAIDU-ERNIE | 中文技术博客精确 CDX 连接失败；PaddlePaddle/ERNIE main GitHub 同窗日期过滤无提交。 | 受阻 | 需同期可读技术目录或作者具日制品。 |
| SRC-XIAOMI-MIMO | [发行人报告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个 MiMo 开放推理模型在 2025-04。 | 不适用 | 仅该模型线。 |
| SRC-MINIMAX | 官方英/中文与 Agent 技术博客 CDX 源端连接失败或超时；MiniMax-01 main 日期过滤无提交。 | 受阻 | 不能把失败写成无发布；需同期可按日查的官方入口或具名技术原件。 |
| SRC-ARXIV | [当窗 56 次归档索引及窗后榜](../_sources/daily-20230625/DISCOVERY.md#arxiv-原榜)；三摘要组的首尾实际回读均为 06-23 旧榜，06-26 实取下一批。`arxiv.content` 本窗登记为零。 | 已检查 | 只限本窗 CS 原榜和指定登记的相关主题核查，归档不是首发时分或全网保证。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [WebGLM：增加可配置 Searcher](https://github.com/THUDM/WebGLM/commit/8e0cd293fee4c8ef957b159cbf9bdc041054433f) | 2023-06-24 | 更换初检来源的能力与旧依赖隔离、候选字段等价是三项不同承诺；2 + 2 + 1 = 5 | 深入完成 | 仅报告：确版的配置与兼容性反例，Ch76 的检索与证据职责不变 |

## 4. 证据与知识整合

### [WebGLM：增加可配置 Searcher](https://github.com/THUDM/WebGLM/commit/8e0cd293fee4c8ef957b159cbf9bdc041054433f)

[作者 News](https://github.com/THUDM/WebGLM#news)标 06-24，[确切变更](https://api.github.com/repos/THUDM/WebGLM/commits/8e0cd293fee4c8ef957b159cbf9bdc041054433f)的 commit 字段为 15:01:16Z，即北京当日 23:01:16；按作者发布日与代码身份归此窗，不能从 commit 推严格首发时刻。不是 WebGLM 论文和蒸馏细检索器再次首发。

精确 diff `arguments.py`、`model/retriever/__init__.py` 与 `model/retriever/searching/`：原默认 SerpAPI 路径保留，新增按配置构造 Bing 路径；两者用 `SearchResult` 暴露统一类型，但新后端的 `snip` 字段为 `None`。更重要的是注册模块仍在选择 provider 前无条件导入 `serpapi.py`，后者在模块顶层检查 `SERPAPI_KEY`，没有即 `exit(0)`；因此不能凭新增参数或 README 说该提交已经无旧凭据可启动。此处仅为静态路径判断，未运行搜索、未测召回、稳定性、配置边界全覆盖或端到端延迟。唯一比较 owner 是 [Ch76「Online Retrieval Pipeline」](../../../../books/part-07-agent/76-rag.md#online-retrieval-pipeline)，现有准入、返回证据与下游核验分责足够；只留版本事实，不改书。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 的不可访问或缺同期机构史档，须同窗可裁日的相应官方目录或带日期的具体作者原件，只重开受影响行；不支持正面证据、候选、Books 或无遗漏断言。腾讯仅在用户解除暂停后重开。

窗外：GitHub 作者公告给 ChatGLM2 06-25 日期；[PyTorch 作者仓历史](https://huggingface.co/api/models/THUDM/chatglm2-6b/commits/main)可见最早的 06-24 17:01:07Z 分片也已经是北京时间 06-25。该模型应在实际归属窗单独检查，不拿文件粒度或 commit dates 证明完整权重的精确时刻。

## 6. 复核

复核者：Wegener（非作者）
结论：通过

[独立回执](../_sources/daily-20230625/INDEPENDENT_REVIEW.md)实取 WebGLM 前后版与三个摘要组首尾、核对 14 行的实际范围和具名排除。仅通过配置路径、导入前置检查与返回字段边界，不签免 SerpAPI、运行可靠性或性能；无 Books 改动。
