# 2025-04-04 Daily：机构来源实际入口与停点

北京时间 2025-04-03，作者记录。相邻日期只为限定目录边界或去重，不加载其他日报候选。页头、原响应与日期单位按各源明写；不扫 Weekly、混元或 Catchup。

## 官方切片与具名事件

| 来源 | 实际覆盖和停止 | 不支持的推论或下一步 |
| --- | --- | --- |
| OpenAI | 复算 [官方 News RSS](https://openai.com/news/rss.xml) 已有完整下载件，872,506 bytes、SHA-256 `7398c2d3c63c6877f55db41e4107f931117da93fbb01d3866241b4ecc5b0da23`。XML `channel/item` 1434 条，按 RFC 2822 `pubDate` 转北京自然日，04-03 为 0；完整文件的日期范围 2015-12-11～2026-12-02。逐条遍历此源记录后停止。PaperBench 官文标 04-02，并已按同一 RSS 定归北京 04-02 | 只签该 RSS 切片的零命中，不推整个机构/未入订阅内容；不重收 arXiv #350 |
| Anthropic | [官方 News](https://www.anthropic.com/news)与 [Claude for Education 具名原文](https://www.anthropic.com/news/introducing-claude-for-education)，后者标 04-02，不是本窗新的模型/运行合同。CDX 04-02～07 找到 Research 04-02 15:27Z（北京窗前）/04-04 23:16Z（窗后）、News 04-04 23:16Z、Engineering 04-06 11:03Z；四份原样回放全为 HTTP 429 | 受阻，不重试这些入口；取得近窗可读历史响应或具名原发布才恢复，不把窗口前校园合作当零 |
| Google AI | [Research 4 月 Blog](https://research.google/blog/2025/04/)实读 04-02 ECLeKTic、04-03 scientific problem-solving、04-08 Geospatial 三卡。04-03 是科学问题求解专门评测，按 ROADMAP 的 AI for Science 暂缓；不把它当通用服务研究。 [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/)的 04-01／04-08 可见界，04-02 [安全报告官发](https://deepmind.google/blog/taking-a-responsible-path-to-agi/)与当窗 #351 同核心，已有[前日定点记录](../../03/README.md#2-来源覆盖)；只做同族去重，不能借此声称旧日已完成验收 | Pubs 的 04-02 16:52Z 原样回放 429，即停；04-02～07 未见该精确路径其它原样成功索引。只签可见 Blog 和 p3，不报 Pubs 全覆盖 |
| Meta / FAIR | [Meta AI Blog p5](https://ai.meta.com/blog/?page=5)实读所载日期，04-02 Tavus 是应用介绍，04-05 Llama 4 为窗外模型公告；页内不是严格按时间排序。FAIR Publications 精确路径的近窗 CDX 响应空 | Blog 切片已做；缺可定日 FAIR 出版清单，空索引不等零不扩展 |
| Qwen | [Blog p3](https://qwenlm.github.io/blog/page/3/)与 [p2](https://qwenlm.github.io/blog/page/2/)相邻切片：p3 见 03-28 QVQ-Max、03-27 Omni，p2 近端至 04-29 Qwen3 后续技术卡。跨页日期边界处未见 04-03 技术博文 | 只声明该分页切片，不把 04-29 当首发时刻或完整官仓历史 |
| DeepSeek | [API 变更日志](https://api-docs.deepseek.com/updates/)实见 V3-0324 后下一条 05-28；只为变更日志时序，无本窗条目 | 不推所有技术仓的历史提交；有具名同窗研究发布才定点核 |
| Moonshot | [现行平台日志正文](https://platform.kimi.com/blog/posts/changelog)在 02-17 和 04-07 之间无版本条目；旧博客精确路径 04-02～07 CDX 空。另定位 [Kimi-VL 官仓](https://github.com/MoonshotAI/Kimi-VL)，不把其后发布或当前仓内容倒填 | 现有日志不是全机构；缺旧目录，须近窗原始历史页或具名公开记录 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)旧路径 04-02～07 CDX 空；[GLM-4 官仓 News](https://github.com/zai-org/GLM-4#news)标 04-14 的 32B，是窗外具体事项 | 缺可定日 Research 历史清单，空查询不等零 |
| Seed | [论文年份升序 page_token=20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)尾为 04-02 ID 833；[page_token=40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=40)起始两条均为北京时间 04-03（ID 205、251，`PublishDate=1743609600000`），下一条为 04-10 ID 208。`x-tt-locale: en`，按 `ArticleMeta.PublishDate` 毫秒时间戳转日；只读目标卡和最近两边。从第二个文章类型的升序首屏未见该窗日期；不把不明的新目录当全部技术博客 | [ViCaS](https://arxiv.org/abs/2412.09754v1)同核心 2024，稿卡不重收。Multi-SWE 的具名开放另核，见下 |
| ERNIE | [中文技术博客旧地址](https://ernie.baidu.com/blog/zh/)返回现站页面，不露 04-03 历史目录；旧路径近窗 CDX 空 | 不能把现站或索引空作零；得同窗原档或具名技术原件才恢复 |
| MiMo | [发行方季度材料与具名首模型仓旁证](#小米-mimo-当窗适用性) | 本窗不适用，仅此已具名研究线 |
| MiniMax | [官方 Speech-02](https://www.minimax.io/news/speech-02-series)标 `2025.04.02`；只按该具名日级，不造公开时刻。Agent 技术旧路径近窗 CDX 空 | 缺历史技术列表或同窗具名原件；窗外产品单项不替目录 |
| 混元 | 用户暂停，不访问、不替代 | 只等用户重新授权定位本窗 |

CDX 查询参数统一为精确 `url`、`from=20250402`、`to=20250407`、`filter=statuscode:200`、`collapse=timestamp:8`；返回的是成功索引切片，既不是实际正文，也不证明从未发布。未向 429 重放入口重发。

## 机构来源续核与停止点

以下只收窄当窗技术范围，已明确的访问限制不重试，现行目录不冒充历史快照。

- **Meta / FAIR：可检查的现行论文目录已跨窗。** 实读官方 [Publications p8](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=8) 与 [p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)；p9 日期顺序跨窗的相邻条是 04-04 [Multi-Token Attention](https://ai.meta.com/research/publications/multi-token-attention/) 与 03-30 [Through-The-Mask](https://ai.meta.com/research/publications/through-the-mask-mask-based-motion-trajectories-for-image-to-video-generation/)，两条正文题名及作者与目录相符。前者和[前日报同核心 v1](../../03/README.md#multi-token-attention)相同，已按北京时间 04-02 的 arXiv 公告归档，后贴官网卡不重收；后者是窗前目录项。保留原 Blog 的 04-02 Tavus 应用和 04-05 Llama 4 观察。只签当前官方目录和 Blog 切片，历史动态目录的空 CDX 不作零遗漏。
- **Moonshot / Kimi：旧平台缺口保留。** 原平台日志的 02-17 / 04-07 相邻界不变。定点打开 [Kimi-VL 官仓 News 与模型链接](https://github.com/MoonshotAI/Kimi-VL#3-news)、[发行模型创建字段](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Instruct) `2025-04-09T08:07:06.000Z`、[Apr 9 首提交与上传](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/commits/main)和[技术报告 v1](https://arxiv.org/abs/2504.07491v1) 04-10 提交。它们支持具名资产晚于本窗；构建/提交时刻不作全面官发时间，不扫描组织普通提交。不替旧目录；只等近窗原始清单或具名原件再恢复。
- **Z.ai：旧 Research 缺口保留。** [现行官方 New Released](https://docs.z.ai/release-notes/new-released)可见最早日期为 2025-09-30，属于另一段历史。加上已读 GLM-4 32B 的 04-14 官仓 News，仅排这条窗口外，不能据此签 04-03 Research。停止于原目录空索引、当前 release 尾项与已知模型公告。
- **ERNIE：旧中文博客缺口保留。** [发行方一季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)的月级区别可由具名官文落到日期：[百度智能云 4.5/X1](https://cloud.baidu.com/news/news_463e8d84-17a5-40e0-a178-b5add18623e4)为 03-16，[Create2025 的两项 Turbo](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda)为 04-25，均不入本窗。[官仓 News](https://github.com/PaddlePaddle/ERNIE)可见 ERNIEKit v1.0 为 2025-06，[发行方二季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2025-results/)也仅把开源 4.5 系列限定在 6 月。不把具名型号、工具包或后公开权重替代旧博客目录；重开限同窗可定日历史目录或技术原件。
- **MiniMax：历史技术列表缺口保留。** 注册的 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)当前重定向到 MiniMax Code Research，实见栏目底部 2026-09-19，列表不含 2025 日期，不能代表旧 Agent 历史。沿用 04-02 Speech-02 官文和旧 Agent 精确空索引的原边界，不把新站或另版产品页当本窗。据近窗原始技术列表或具名内容再开。
- **Anthropic / Google：既有受阻保持。** 原四个 Anthropic、一个 Google Pubs 近窗回放的 429 均未重发；可读 News/Blog/DeepMind Publications 及已有具名事件照用，不能证明受阻目录没有条目。混元用户暂停未访问或替代。

## Multi-SWE-bench 发布线索

- [Seed 稿卡](https://seed.bytedance.com/en/public_papers/multi-swe-bench-a-multilingual-benchmark-for-issue-resolving)与[项目官仓 News](https://github.com/multi-swe-bench/multi-swe-bench#news)同给 04-03，后者明确记录基准与训练数据公开；与仅有稿卡的 ViCaS 不同。卡给 7 个非 Python 生态、1,632 个评测 case、4,723 个训练样本。非作者已核两个对应快照在北京 04-01 有文件提交；提交不证明当时公开权限，只采用本窗具名开放事件，不断言全球首次可取。
- [2504.02605v1](https://arxiv.org/abs/2504.02605v1)的提交为 Apr 3 14:06:17 UTC，且不在实际 04-03 CS 公告；不能倒填 arXiv 正文或把提交当发布。同一释放若继续，只采用此窗稿卡与具名开放原件，不借后出的评估结果。
- 作者解析发布者固定提交 [评测树](https://huggingface.co/datasets/ByteDance-Seed/Multi-SWE-bench/tree/a99506089595a644a49d0c7738586c1e7fdc3b01)与 [RL 树](https://huggingface.co/datasets/ByteDance-Seed/Multi-SWE-RL/tree/532b1730f93f3161766f27c0e2898a8ac5153d1b) 的树 JSON。评测树七语言目录；RL 初始数据目录同为七类，另有一个占位目录，不计后加材料。仅静态解析同 repo 的两份 `fmtlib/fmt` JSONL，实际比对 `number`，评测 41 行、RL 11 行、此切片 0 个重叠。每行都有 base SHA 及三种作者保存的测试结果；该切片的 `f2p_tests` 为空，`p2p_tests` 非空为 21/41 与 3/11。未执行测试、未读取补丁内容作操作性判断、未遍历其他 repo，也不将 0 个 PR 重叠当全库去污染。正式作者处置见 [EVIDENCE](./EVIDENCE.md#multi-swe-bench--multi-swe-rl04-03-开放标准)。

## 小米 MiMo 当窗适用性

- 同步[非作者来源回执](./INDEPENDENT.md#来源定点交接与剩余)：[发行方季度材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)给首个开源推理模型在 4 月推出，[发布方具名首模型仓](https://huggingface.co/XiaomiMiMo/MiMo-7B-Base/commits/main)的建仓旁证为 `2025-04-29T23:41:27.000Z`（北京 04-30）。合用只判本窗这条 MiMo 研究线不适用，不以建仓替精确公开时刻，不推小米全部研究。原 GitHub API 403 未重试。

## llama.cpp #12722 前置正确性补查

检查时间：2026-12-02T16:07:38+08:00。`SRC-LLAMA-CPP` 由 04-06 独立回读指出的前置修复定点触发，范围只含 #12722 及对应发布，不扫全 PR、不倒填 #12767。

- **事件与承载。** [PR 正文和合入时间线](https://github.com/ggml-org/llama.cpp/pull/12722)的原始 `datetime` 分别为 `2025-04-02T15:29:20Z`（创建，北京 04-02 23:29:20）和 `2025-04-02T17:12:30Z`（合入 `master`，北京 04-03 01:12:30）。合入事件链接 [`92e3006bb69dfeb656ccf5c7c1c1efadb03c88c2`](https://github.com/ggml-org/llama.cpp/commit/92e3006bb69dfeb656ccf5c7c1c1efadb03c88c2)，GitHub 公共 Git `refs/tags/b5030` 直接指向该 SHA；[官方 Release](https://github.com/ggml-org/llama.cpp/releases/tag/b5030)正文列明 #12722，原始 `datetime=2025-04-02T18:23:08Z`（北京 04-03 02:23:08）。[资产清单](https://github.com/ggml-org/llama.cpp/releases/expanded_assets/b5030)列 Ubuntu／Windows x64 Vulkan 构建及同标签源码包；核到标签和清单，不认证二进制内容或实机结果。一次 REST 请求 403，未重试；合入与承载由可见官网时间线、提交和 Git 标签直接确认，不以 PR 创建或关闭代替。
- **受影响证据。** 实读上述合入补丁两文件和[同 SHA 的 `mul_mmq.comp`](https://github.com/ggml-org/llama.cpp/blob/92e3006bb69dfeb656ccf5c7c1c1efadb03c88c2/ggml/src/ggml-vulkan/vulkan-shaders/mul_mmq.comp#L322-L352)：`wsir < WMITER`、`cr < TM`，本地 `cache_a_dm` 的索引覆盖 `WMITER * TM` 个位置；旧分配只有 `TM`，修补后的标量和 `vec2` 分支均按完整范围分配。另一文件的两处 `f` 后缀变化不解释这个容量缺口。PR 作者报告旧路径输出 NaN，并观察到修后部分提速消失；同页评审未运行，未披露可比负载、硬件、运行参数或计时，不采用 occupancy 猜测，不作独立复现或跨设备保证。
- **准入与处置。** 具体修正是：不能把旧 DP4A 路径上的计时当成正确推理的提速证据，须先对受影响路径做数值回归再比较性能。作者评分 `3 + 1 + 1 = 5`（正确性纠错、单 shader 路径、版本相关），按纠错只深入受影响补丁。仅报告：Ch49 已区分表示与 kernel 数值验收，不把这里的数组尺寸修补升格为新量化设计。主线合入与发布是同一补丁的两项事件，同一日报只计一个家族。独立复核待非作者完成。
