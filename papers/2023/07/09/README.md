# Daily Research — 2023-07-09

**规范：** V3
**窗口：** 2023-07-08 ～ 2023-07-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T16:56:00+08:00

## 1. 结论

本窗的四份 arXiv 回放均仍是 07-07 公告。唯一候选来自 PyPI：`chatglm-cpp` 0.2.0 是首个现存可核验的 Python 源码分发包。它补的是交付，不是同一 C++ 兼容机制首发。该项完成标准审阅，仅报告；机构历史限制已隔离，整日独立复核通过。Ollama 预览发布属于次窗。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)1,481 个条目按实际日期筛，当窗为零；旧 Research 两个确键复取为有效空。 | 已检查 | 可见 RSS 已查，旧 Research 档不能断言无遗漏，取得同期目录时定点重开。 |
| SRC-ANTHROPIC | Research 与旧 News 精确键均无回放；[已有官方 News 快照](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)58 个日期中 06-29/07-11 夹窗。 | 受阻 | 只证快照切片，缺同期 Research/News 具日索引或原件。 |
| SRC-GOOGLE-AI | [Google Research 7 月博客](https://research.google/blog/2023/07/)7 日及 10 日夹窗，Publications 与三个旧/现 DeepMind 确键复取为有效空。 | 受阻 | 需同期可裁到日期的出版原档或直接发布。 |
| SRC-META-AI | [旧 FAIR 首页四份当窗快照](../_sources/daily-20230709/DISCOVERY.md#独立回执指出的具名核查)的 13 个相关出版/博客链接同序，代表论文指向较早原稿。 | 受阻 | 首页已查，缺同期具日 Publications/News 原件。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)当窗精确 CDX 无回放。 | 受阻 | 等同期目录/技术原件。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)当窗旧根精确 CDX 无回放。 | 受阻 | 等具日研究原档或作者制品。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)精确键当窗无回放。 | 受阻 | 需要同期目录或具名制品。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未恢复主站或备用入口。 | 受阻 | 仅用户解除后恢复。 |
| SRC-ZAI | [官方 ChatGLM2 主支及更新年表](../_sources/daily-20230709/DISCOVERY.md#独立回执指出的具名核查)唯一在窗提交只改许可联系方式；Research 确键无回放。 | 受阻 | 技术增量已判排除；仍缺机构同期具日原件。 |
| SRC-BYTEDANCE-SEED | [当前 2023 英文论文及博客目录](../_sources/daily-20230709/DISCOVERY.md#发布日期与机构边界)：论文 11 条到末页，最近 06-13 与 08-28；博客该口径为零。 | 受阻 | 现有回填范围已查，缺同期历史目录或可定日的具名原件。 |
| SRC-BAIDU-ERNIE | 中文博客确键无回放；[官方 develop 日历切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-07&until=2023-07-09)无可见提交，发行列表最接近的具名可见为后续 ERNIE 4.5。 | 受阻 | 现存代码/发行记录不替代同期官方公告或可定日模型制品。 |
| SRC-XIAOMI-MIMO | [发行人报告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将首代 MiMo 开放推理模型列于 2025-04。 | 不适用 | 限 MiMo 模型线。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)当窗精确键无回放。 | 受阻 | 缺同窗可核的技术原件。 |
| SRC-ARXIV | [四份同期公告回放](../_sources/daily-20230709/DISCOVERY.md#公告与登记)三组都是 260 / 36 / 188，属于 07-07；同窗登记为 0。 | 已检查 | 只限本窗恢复的公告与登记；不从它排除其他系统制品。 |
| 表外：[chatglm.cpp](https://github.com/li-plus/chatglm.cpp) | [PyPI 0.2.0](https://pypi.org/project/chatglm-cpp/0.2.0/)与作者 [PR #11](https://github.com/li-plus/chatglm.cpp/pull/11)原始制品及提交身份。 | 已检查 | GitHub Release API 403，不替代 PyPI 时刻；不把第三方包装算模型发布。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [chatglm-cpp 0.2.0 源码发布](https://pypi.org/project/chatglm-cpp/0.2.0/#files) | 2023-07-08 | 同一轻量模型的本地推理路径可作为 Python 源码工件交付，明确运行时、转换后权重格式和装载器要同时匹配。2 + 1 + 2 = 5 | 标准完成 | 仅报告：发布边界与确版兼容，不是量化算法或性能结论 |

## 4. 证据与知识整合

### [chatglm-cpp 0.2.0 源码发布](https://pypi.org/project/chatglm-cpp/0.2.0/#files)

[PyPI 原始 JSON](https://pypi.org/pypi/chatglm-cpp/0.2.0/json) 的单件 sdist 在 `2023-07-08T04:34:37.436295Z` 上传；现存发布序列从该版开始，不用它证明库全球首发。作者 07-02 已合并对两种 GLM 的同一 `Pipeline`、Python 绑定工作和 GGML 文件 `model_type` / `version`，旧量化布局须重新从原权重转换。0.2.0 增加有版本的 Python 源码分发，不含现成权重、预构建 Python wheel 或 README 引用的根级转换脚本；转换另取匹配的仓库版本。版本页性能表为 16 线程 Xeon 8260，未同等验证 Mac、输出质量和服务延迟，不采用孤立加速数字，也不为一个工具发包改写通用交付正文。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- OpenAI、Anthropic、Google、Meta 只关闭 §2 的可读 feed、月档和首页切片；缺同期具日 Research/News/Publications 原档。Qwen、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 缺同期官方目录或可定位、可定日的作者技术原件；只有拿到对应材料时按 [具体原始停点](../_sources/daily-20230709/INDEPENDENT_REVIEW.md#修订后复核) 定点重开。腾讯仍暂停，只有用户解除后恢复。
- arXiv 的 12 个专类确键无回放，不从宽榜断言各类无遗漏；若获得当期官方窄榜或可归本窗的具名事件，再对受影响主题定点重开。

窗外线索：[Ollama `v0.0.1`](https://github.com/ollama/ollama/releases/tag/v0.0.1)发布时刻为北京 `2023-07-09T01:25:48+08:00`，已交 [07-10 日报](../10/README.md)，不移入本窗。

## 6. 复核

复核者：Helmholtz（非作者）
结论：通过

[独立复核](../_sources/daily-20230709/INDEPENDENT_REVIEW.md#修订后复核)核 14 个登记来源、表外唯一候选及窗外排除；四个公告未换榜，Meta 快照链接同序，ChatGLM2 联系方式改动非技术发布。核了确版源码包、转换脚本缺失与较早的装载接口，确认仅报告；无 Books 写后事项。保留项不作来源完整性或正面证据。
