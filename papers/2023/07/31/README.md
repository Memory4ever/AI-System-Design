# Daily Research — 2023-07-31

**规范：** V3
**窗口：** 2023-07-30 ～ 2023-07-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T21:10:01+08:00

## 1. 结论

本窗确认候选 0，已独立复核。三组 arXiv 捕获尾均为 07-28 旧榜；下一批在北京时间 07-31 上午实取，DataCite 本窗登记补检为零。具名工程项中，Together 32K 的本窗提交只改 README 的 BOS 选项，实际 tokenizer 默认值改动在窗外；llama2.c 的大文件兼容改动在窗内只公开为 PR，此后才合入。未采用新 Books 证据，不写共享书稿；同期书目缺口单列。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)1,481 个带时区日期裁切为零，最近为 07-26、08-01；Research 精确路径带/不带尾斜杠的 CDX 均空。 | 已检查 | 只限 RSS 及实查入口，未取得本窗 Research 回放。 |
| SRC-ANTHROPIC | Research、News 两条本窗精确 CDX 空；[旧官方 News 原件](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)重取并解析 `publishedOn`，邻接 07-26 与 08-08。 | 受阻 | 当前能恢复的旧 News 不能代替本窗独立 Research。 |
| SRC-GOOGLE-AI | [Google 七月博客](https://research.google/blog/2023/07/)9 卡、分页同序，最晚 07-26；[DeepMind 旧新闻段](https://deepmind.google/blog/page/11/)核 RT-2 作者发文为窗外。[本窗 Publications 壳](https://web.archive.org/web/20230730121647/https://research.google/pubs/)200，声明的实际书目 JSON 回放为 Wayback 404。 | 受阻 | 不把壳页或存档 404 写成无论文；需恢复对应 JSON、按日目录或作者具日原发。DeepMind 独立旧 Publications 精确 CDX 空。 |
| SRC-META-AI | FAIR 根同窗 CDX 四记录，实取[首](https://web.archive.org/web/20230729161200id_/http://research.facebook.com/)与[末](https://web.archive.org/web/20230730154613if_/https://research.facebook.com/)六张研究卡同序；两张具名相关卡回绑旧作者稿；[Llama 2 厂商发布](https://about.fb.com/news/2023/07/llama-2/)为 07-18。 | 受阻 | 中间两份重试未取；独立 FAIR Publications 和旧/现 Research 精确 CDX 空。仅可见精选，不是历史日目录。 |
| SRC-QWEN | 官方 Blog 精确 CDX 空；Qwen 与 Qwen-VL main 作者仓窗口筛均为零。 | 受阻 | 缺同期可裁日官方档或具日作者原件。 |
| SRC-DEEPSEEK | 官方根页 CDX 重试 TLS；DeepSeek-Coder main 日期筛为零。 | 受阻 | 连接失败不作零档判定；需同期 Research 或具名作者技术原件。 |
| SRC-MOONSHOT | Kimi Platform Blog 精确 CDX 重试 TLS；官方 `.github` main、作者站 master 日期筛为空。 | 受阻 | 两仓不是历史发布全集；需同期发布或具日制品。 |
| SRC-TENCENT-HUNYUAN | 暂停，未查主或备用入口。 | 受阻 | 仅用户恢复后重开。 |
| SRC-ZAI | Research 精确 CDX 重试 TLS，官方 release notes 同窗 CDX 空；ChatGLM 与 ChatGLM2 main 日期筛为空。 | 受阻 | 缺当期 Research 或确日原件；仓无提交不等于没有研究。 |
| SRC-BYTEDANCE-SEED | Research 精确 CDX 空、Public Papers 同窗查询 TLS；现行英语论文 API 年筛实取 10+1，英语和简中 Blog 年筛均为 0。 | 受阻 | 仅当前 Seed 回填，历史公开日需同期具日来源。 |
| SRC-BAIDU-ERNIE | ERNIE 中文博客精确 CDX 重试 TLS；作者仓 main、develop 日期筛均为空。 | 受阻 | 缺当期技术博客档、制品确版或作者报告。 |
| SRC-XIAOMI-MIMO | [发行人报告第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)给出首个公开 MiMo 推理模型在 2025-04。 | 不适用 | 仅这条模型线。 |
| SRC-MINIMAX | 英文、中文、Agent 技术博客精确 CDX 重试 TLS；MiniMax-01 main 日期筛为空，发行人只列月级主要里程碑。 | 受阻 | 需同期日级技术目录或具日作者制品，不能用仓空或月级空档外推。 |
| SRC-ARXIV | [本窗直接前后榜](../_sources/daily-20230731/DISCOVERY.md#同期公告和补检)：104 个捕获、三个摘要组；三组尾 273/48/169，同为 07-28；窗后新榜 224/34/152。指定发行方 DataCite 同窗注册补检 0。 | 已检查 | 限实际 `cs/new`、名义节律和指定发行方登记，不证明站外首发或未捕获事件为零。 |
| 表外：[Together 模型卡](https://huggingface.co/togethercomputer/LLaMA-2-7B-32K/commit/3a0ec1464e1f647518afc17f289e9d966862c0b8) | 实取前后树和 README 原件、对照作者文中指定的 Transformers 版本；实际配置改动在北京时间 07-31。 | 已检查 | 只审 BOS 示例与配置，未验证生成质量或发布首时。 |
| 表外：[llama2.c](https://github.com/karpathy/llama2.c/pull/179) | 定点复核 Windows 大文件 PR、匹配有界仓日志和合并钟，另核 CI 提案及 OpenMP 原 PR 的本窗评论。 | 已检查 | 未运行 Windows/加速实验，不以 Git 提交时间当主线发布。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无确定本窗候选。[具名处置](../_sources/daily-20230731/DISCOVERY.md#具名原件和处置)覆盖模型卡修订、未合并的局部兼容提案及旧发表事件。

## 4. 证据与知识整合

没有可采用的新证据。Together 的一行示例会改变是否自动插入 BOS，但该版未更改机器读取的 tokenizer 配置或制品；不由示例改动反推模型或全体用户默认行为变化。llama2.c 当窗提案是所在 Windows loader 的大文件类型/文件定位接口修复，后续合并和独立 CI 可编译检查不是当窗的发行或可运行大模型证据。两项不改变 Books 已有的 tokenizer 特殊符号策略与制品运行时兼容验收边界。

## 5. 缺口与下一步

- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** Google 的确切 JSON/按日书目、DeepMind 与 FAIR 的按日出版记录、Anthropic Research 及 §2 其余历史机构记录，只在取得本窗可裁日的原目录或确切日期的技术原件时重开相应行。腾讯继续暂停。

窗外：北京时间 07-31 上午实取下一 arXiv 榜；Together 的默认配置记录也已越过本窗。此日报不改变这两项其它日期的处置。

## 6. 复核

复核者：主协调（非本日作者）
结论：通过

[独立回执](../_sources/daily-20230731/INDEPENDENT_REVIEW.md)复算三组原榜、窗口、刊目 404 与机构来源范围，并实核 Together 仅示例变更、llama2.c PR/合入与测试不等同。未将外部缺口视为零命中。V3 校验随本日验收执行。
