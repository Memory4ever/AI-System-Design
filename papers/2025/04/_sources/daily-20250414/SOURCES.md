# 04-14 Daily：来源、窗口与停点

Harvey；只核北京时间 2025-04-13。下述临时原件位于 `/private/tmp/codex-daily-20250414.iGSDLs/`，只保 URL、精确日期、必要摘取与指纹。未访问混元、不用 Catchup 或 Weekly，不写其他日期。

| 来源 | 实际处理 |
| --- | --- |
| OpenAI | [04-13 02:36:47Z Research Index](https://web.archive.org/web/20250413023647id_/https://openai.com/research/index/) 实取 241,270 B，SHA-256 `dd176466aa0887a7844c6ec4ddcf0d7e26fbae64a464ed10953e050a3ebb7518`，近窗最晚研究卡为 BrowseComp 04-10。[官方 RSS](https://openai.com/news/rss.xml) 解出 1,434 个 item 并转北京：当窗只有三条业务教程，原文均响应 200；GPT-4.1 为北京 04-14 18:00。详见[具名排除](DISCOVERY.md#代表排除)，不从目录泛称整个机构无其他渠道。 |
| Anthropic | [Research 04-12 07:34:55Z](https://web.archive.org/web/20250412073455id_/https://www.anthropic.com/research) 370,069 B（SHA-256 `7b247d66df654c9abe9b18627934125c2e79862e1dca7ca84be0dad31d633a98`）和 [04-19 01:10:54Z](https://web.archive.org/web/20250419011054id_/https://www.anthropic.com/research) 370,139 B 的最新 `publishedOn` 均为 04-08 15:00Z。[News 04-20 00:28:20Z](https://web.archive.org/web/20250420002820id_/https://www.anthropic.com/news) 有 04-09 17:00Z／04-15 16:35Z 卡；[Engineering 04-07 23:10:33Z](https://web.archive.org/web/20250407231033id_/https://www.anthropic.com/engineering) 250,792 B 与 [04-25 15:15:10Z](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering) 247,933 B 实卡给 03-20／04-18 边界。[精确窗 Research CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&from=20250412160000&to=20250413155959&filter=statuscode%3A200&output=json&fl=timestamp,original,statuscode) 空不否定上述真实夹窗。[独立回执](INDEPENDENT.md#来源与排除样本)确认这三路可见范围已检查，不外推全历史。 |
| Google AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 04-08 TxGemma 和 04-22 社会、技术进展研究之间无本窗卡，[Research 四月 Blog](https://research.google/blog/2025/04/) 04-08／04-17 夹窗。[官文 DolphinGemma](https://blog.google/innovation-and-ai/products/dolphingemma/) 官期 04-14，不移日期、不展开科学议题。Google Pubs 的 04-12–15 精确路径 CDX 无档；已尝试 [04-20 最邻后档](https://web.archive.org/web/20250420190901id_/https://research.google/pubs/) 并实取 266,532 B，排序字段为 `publication__year`，不能替日级旧列表。 |
| Meta / FAIR | [Publications p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9) 实列 Multi-Token Attention 04-04、Autoregressive Distillation of Diffusion Transformers 04-14；[Blog p5](https://ai.meta.com/blog/?page=5) 为 Llama 4 04-05／04-17。精确当窗 Research 根路径 CDX `[]`，邻后 04-15 05:37:38Z 命中索引但此轮回放超时，不重复请求；两相邻现存分页不能签整个旧历史。只以 [Llama 4 官文](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)核发布时间及版本分离，不重立榜分或开全历史研究任务。 |
| Qwen | [Blog p3](https://qwenlm.github.io/blog/page/3/)及[相邻 p2](https://qwenlm.github.io/blog/page/2/)实见 QVQ-Max 03-28／Qwen3 04-29 夹窗；只在这段目录定点，无已知同窗新稿。 |
| DeepSeek | 实读 [官方动态](https://www.deepseek.com/news/)及页面展开数据，近窗 03-25 V3-0324／05-28 R1 更新；[API 日志](https://api-docs.deepseek.com/updates/) 技术版本为 03-24／05-28。只记相关页面，不重开其他日报的时钟或模型资产。 |
| Moonshot | [Kimi Platform Blog](https://platform.kimi.com/blog) 04-07 产品调价／05-06 平台文章；[日志](https://platform.kimi.com/blog/posts/changelog)近窗 04-07。Kimi-VL 是[官仓](https://github.com/MoonshotAI/Kimi-VL)的窗前具名发布，不遍历整个组织。无本窗常规博客/日志新条；只有具名新资产证据才核仓版本。 |
| 腾讯混元 | 用户暂停，未访问组织、官网和替代入口。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)取现行页、精确北京窗 CDX 空，缺旧目录。[官仓 04-14](https://github.com/zai-org/GLM-4#news)和[同窗初始化树](https://huggingface.co/api/models/zai-org/GLM-Z1-Rumination-32B-0414/tree/159cb0baac)分开；后者只是空壳，见[具名排除](DISCOVERY.md#代表排除)。未将初始化当公开。 |
| Seed | `x-tt-locale: en`，实取 [2025 论文升序 token40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=40)19 条，邻接 04-10 ID208 Seed-Thinking、04-14 ID830 VAPO；[技术 Blog token0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0)17 条，03-12 后即 04-14 ID2129／2437。两切片已跨窗，未扫更多页。SHA-256 分别 `e26320358de7f7c1f563bdda8f67b4db19c0aaf136c6aafde472501636a561b0`、`ea0f0d9840d82dee4de9adae0cab02b3c448a18d1b5fb09564e3ca45901d9ba7`。本日无该目录新增，另核窗外官文和旧稿身份。 |
| 百度 ERNIE | [旧博客](https://ernie.baidu.com/blog/zh/)现回站模板，精准窗 CDX `[]`。定点实际 [04-02 X1 企业 API](https://cloud.baidu.com/news/news_4d0aea72-f27d-4e64-a9e7-89d4123e0118)／[04-25 ERNIE 4.5 Turbo / X1 Turbo](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda)为窗外；缺本窗技术目录。 |
| 小米 MiMo | [小米开源技术史](https://tech.mi.com/opensource)标首个开放推理模型的系列身份；[官方 MiMo-7B 资产 API](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base) `createdAt=2025-04-29T23:41:27Z`，仅限定注册系列未到公开期，不将资产创建时钟作首次可见。 |
| MiniMax | 查 [英文研究](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)现行入口；[04-13 08:53:44Z 英文官网回放](https://web.archive.org/web/20250413085344id_/https://www.minimax.io/) 134,672 B，SHA-256 `4106a8af3a889b45fc33661620a74796cd487e491d09ece1e42867dac11c1f63`，有 Speech-02、MiniMax-01 等既有条目。具名 [Speech-02 系列](https://www.minimax.io/news/speech-02-series)标 04-02；Agent 路径本窗 CDX `[]`，不能将英文首页精选替中文/Agent 日级技术史。 |
| arXiv | [实际前、窗内、后榜](DISCOVERY.md#实际-cs-原榜)和精确北京窗 CDX；窗内 CS New/Cross/Replacement 都仍是 04-11 正常批。只按具名窗口读目录，不重筛前/后批。 |
| Skywork（表外） | [首发固定仓、卡、代码](DISCOVERY.md#首批拟入选-skywork-or1)，本窗 04-13 公开说法相互印证，[作者机制与评估](EVIDENCE.md#skywork-or1-首发受限证据)定位到固定实现。32B/7B Preview 各自的 HF 提交接口此次为 401，不重复或绕过；不妨碍同窗的 Math-7B 固定卡和项目仓相关命题，不用它认证三个精确权重首次可用时钟。 |

**实际按需。** 只就 Skywork 04-13 release 读取其原实现，不泛扫 verl 上游或五月报告；近窗的产品说明与仓初始化没有独立的协议/编译、会议发布或修复命题，未触发其他按需全目录。

## 停点与重开

作者侧普通待办：无。非作者已实核首发、原榜、排除样本与来源边界，见[整日独立回执](INDEPENDENT.md)。

本窗终态保留项：Google Research Pubs、FAIR、Z.ai、ERNIE 以及 MiniMax 中文/Agent 缺本窗带日历史，现有片段仅覆盖上表范围。仅收到同窗可定日官方旧目录或具名稿时定点重开；混元须用户解除暂停。Skywork 要采用控制器对收益的因果贡献，需固定首发运行配置及同预算开闭对照，或含该对照的完整可定日首发正文；更晚的技术报告不补本日。上述限制不支持正面证据、Books、无遗漏或性能与安全保证。
