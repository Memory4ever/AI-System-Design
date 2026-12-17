# 2023-12-01 Daily：机构来源原件与边界

只查 2023-11-30 BJT（UTC `[2023-11-29T16:00Z, 2023-11-30T16:00Z)`），为恢复目录用 11-23～12-07 的邻近索引检索。快照时间与提交时间不替代公开时间。

| ID | 实取原件、停止范围与目前限制 |
| --- | --- |
| SRC-OPENAI | [新闻 RSS](https://openai.com/news/rss.xml) 1,450 个实际 XML item，按 publication 字段转北京时间，11-30 无条目，最近的 11-29 16:00 为 CEO/董事会公告；不由 RSS 推 Research 全目录。[API changelog 2023-11](https://developers.openai.com/api/docs/changelog#november-2023)只在 11-30 记 Deno SDK，GPT-4 Turbo 等接口变动为 11-06。定点检查 Deno 发行确版，只看到当日新增客户端分发的说明，不能推模型推理机制或后端兼容。 |
| SRC-ANTHROPIC | [官方新闻](https://www.anthropic.com/news)当前列表不能代表 2023；Research/News 两个历史 CDX exact 查询（11-23～12-07）TLS EOF。[Claude 2.1 官文](https://www.anthropic.com/news/claude-2-1)明确 11-21，非本窗。待重新取得同窗目录正文或具名日期原件，不记零。 |
| SRC-GOOGLE-AI | [Google Research Blog 11 月档](https://research.google/blog/2023/11/)实际正文最晚一张 11-22（暂缓领域）；[Publications 原页回放](https://web.archive.org/web/20231130173735id_/https://research.google/pubs/)为 11-30 北京自然日右界之后的页壳，日级记录未由动态模板加载。[DeepMind GNoME](https://deepmind.google/blog/millions-of-new-materials-discovered-with-deep-learning/)为 11-29 的材料科学过滤项，非通用大模型；DeepMind 目录 exact CDX 切片返回空，不能记机构无发布。 |
| SRC-META-AI | [官方归档页 p10](https://ai.meta.com/global_search/?page=10)以及 [FAIR 十周年原文](https://ai.meta.com/blog/fair-10-year-anniversary-open-science-meta/)交叉确认同日 [Seamless](https://ai.meta.com/blog/seamless-communication/)、[Ego-Exo4D](https://ai.meta.com/blog/ego-exo4d-video-learning-perception/)及 [Audiobox](https://ai.meta.com/blog/audiobox-generating-audio-voice-natural-language-prompts/)官方披露， anniversary 回顾不重计；[11-27](https://web.archive.org/web/20231127042353id_/https://ai.meta.com/research/)和[12-04](https://web.archive.org/web/20231204005120id_/https://ai.meta.com/research/) Research 根正文带相同精选卡、只有年份够不上逐日索引，尚缺正式目录本窗分页或同窗投稿/制品记录。 |
| SRC-QWEN | [原仓确版 README](https://github.com/QwenLM/Qwen/blob/b1d80a9385a73b89e3c3b002fb54b9c432da2925/README.md)按本日声明发布 1.8B/72B base/chat，跨硬件支持与及时的 System Prompt 示例需分清；[72B-Chat 确版卡](https://huggingface.co/Qwen/Qwen-72B-Chat/blob/2cd9f76279337941ec1a4abeec6f8eb3c38d0f55/README.md)有用例和技术配置，上传历史先于公告，旧卡取得 404 不当作无更早制品。 [Qwen-Audio 11-30 时点有效的 README](https://github.com/QwenLM/Qwen-Audio/blob/e81cc2655f744db96f1df46fde39467c5913fb9f/README.md)列独立权重发布，11-15 论文不是这次首公开。 |
| SRC-DEEPSEEK | [年末近窗站点快照](https://web.archive.org/web/20231201042955id_/https://www.deepseek.com/)是跳转/隐私壳，未恢复研究目录。[67B Chat 原发布仓历史](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-67b-chat/commits/main)7 个提交均 11-29 UTC 且北京时间仍 11-29，确版卡同样可访问，不从提交宣称仓当时已对外公开；[论文 v1](https://arxiv.org/abs/2401.02954v1)次年 01 月提交，不能倒投历史窗口。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)实取正文只见后年可见条目（首屏近末为 2025），旧产品根 CDX TLS EOF；缺 2023-11-30 带日技术页，不以站点现存证明未发。 |
| SRC-TENCENT-HUNYUAN | 既有暂停，未查或换入口；恢复需用户明确解除。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当前能访问但未恢复 2023-11 的同日索引；同期目录 CDX TLS EOF。[ChatGLM3 README 路径分支的本窗筛选](https://api.github.com/repos/zai-org/ChatGLM3/commits?path=README.md&since=2023-11-29T16:00:00Z&until=2023-11-30T15:59:59Z&per_page=100)返回 `[]` 仅限这段提交，不能代表旧研究源。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)首屏可读为今目录，[型号系谱](https://seed.bytedance.com/en/seed_model_portfolio)不提供本窗逐日论文；旧论文目录 exact CDX TLS EOF。不能因为现品牌较新就排除早期团队论文，也不从论文名 SEED-Bench 推断属于字节。 |
| SRC-BAIDU-ERNIE | [技术 Blog 当前入口](https://ernie.baidu.com/blog/zh/)返回主页而非旧目录；IR Q3 终点本次 HTTP 403；[官方仓本窗提交端点](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?until=2023-11-30T15:59:59Z&since=2023-11-29T16:00:00Z&per_page=100)为空，仅限当前默认分支。缺 ERNIE 该日归档正文，不能从当期附近财报或现代目录替代。 |
| SRC-XIAOMI-MIMO | [小米正式披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代 MiMo 2025-04，只判 MiMo 来源本窗不适用，不外推到小米通用研究。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)可读当前列表，中文博客路径在 11-23～12-07 exact CDX 返回空索引，不构成 2023 发布史。缺同期带日的具体模型制品/技术页。 |

本窗具名触发先核 TaskWeaver（表外 Microsoft 官方）、Qwen 与 Meta 同日发布。尚可执行的工作是继续查榜的版本差额、闭合证据和 Books，不把上述历史档案缺口提前作为其替代。

## 官方公告的当日事件边界

- [千帆 2023 年 11 月原技术更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B411%E6%9C%88)实读 11-30 三类行，区分 **ERNIE-Lite-8K-0922 新预置服务**（端点公开）与 **SFT/Post-pretrain 新增指定基础模型接纳与单条数据 8192 token 上限**（训练输入合同）。SDK 增预置模型调用说明不是内部兼容实现或新的运行机制。官方既未披露底层训练变化、可执行总 context，亦未给效率和所谓大数据异常的根因/复现；拟按训练平台的公开兼容差额审，不推整个训练框架变化或要写新章。此档是原日行政/产品更新记录，不替 ERNIE 技术 Blog。
- [Seamless 公告](https://ai.meta.com/blog/seamless-communication/)分开模型读流中的 Speech-to-Text/Speech-to-Speech 和风格表达分支，前者能在完整句结束前给输出，后者控制韵律，并声明四模型公开。作者只给粗约量，没有固定时钟分母、p95、硬件、服务并发与稳定性。能确定的是一项改变读入—播放时间合同的官方发布，不以 12-08 的 arXiv 提交或新论文代替当日官文证据。模型/仓是否同时可取得的独立 API 定点重放遇 403；不声称已验证运行。
- [Ego-Exo4D 11-30 公告](https://ai.meta.com/blog/ego-exo4d-video-learning-perception/)的「Originally published」区块与上方 2024-04 更新分开。历史区明确说明同时拍摄第一/第三视角、同步多传感信号与多种按时间对齐的语言注释，并宣布将在 12 月开放部分制品。现行根页是后续版本，不用现代样本数或可下载性倒填。arXiv [2311.18259v1](https://arxiv.org/abs/2311.18259v1) 是另一发表事件，较 11-30 实榜稿件编号与时间不同；同日可确立的是官方宣布及其定日描述，并非所有数据或正文已同日公开。
- [Audiobox 官文](https://ai.meta.com/blog/audiobox-generating-audio-voice-natural-language-prompts/)本窗主要提出研究方向、受限获取及能力说明，12-11 的研究正文与 demo 不移入。对不重复的当日公开信息只保留用途与评价缺口，不写仿制实现，也不由作者声明作通用检测保证。
- Qwen 当期 72B-Chat 原卡的 System Prompt 是具体可用接口和示例，不是对新后训练机制的消融证据。原仓指定 Ascend/DCU 分支当前精确 README 返回 404、官方历史 commits 定点 403；不能从公开宣称导出 kernels 或可测支持，也不把部署异构约束说成普遍不可用。Qwen-Audio 同日发可分发权重的事实，不能重新计旧方法正文。
- [DeepMind SODA](https://deepmind.google/research/publications/44213/)及 [USC](https://deepmind.google/research/publications/50879/)两当前目录都标 11-29；同题同作者的论文读口指向 arXiv 家族，未见独立作者正文的同期时间凭据。登记和官方发榜可确认 arXiv 11-30 BJT；在目录日究竟是提交著录、时区口径还是更早独立公开未解前，不用标签进一步宣布全球首次公开。若找到精确原件，重开这两个家族的早稿归属，不修改其它候选日期。

## 机构补检与停止点

- [OpenAI 11-30 10:16:59Z 历史索引](https://web.archive.org/web/20231130101659id_/https://openai.com/research)实取 331,354 bytes，显示真实研究索引；检出的 `/research/` 卡包括 DALL-E 3 system card、GPT-4V system card、过程监督和既有研究，没有能在此索引中定为 BJT 11-30 的新机制。这里仅覆盖实际可见卡和新闻 RSS、Deno Changelog，不推所有论文。若获同期带日期的新卡或具名正文，定点重开。
- [Anthropic News](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fnews&matchType=exact&from=20231126&to=20231203&filter=statuscode%3A200&output=json)／Research、DeepMind Publications、智谱 Research、Moonshot 根、MiniMax `/news` 的 11-26 至 12-03 exact CDX 已重试，HTTP 200 而索引空，原 TLS 错误不是终态。只限实查路径。另 [MiniMax 中文末页](https://www.minimaxi.com/api/news?page=9&locale=zh)实有 5 项、`hasMore=false`，最早为 2024-10-23；未恢复本窗。各机构恢复需可枚举当期目录或带日的同版正文。
- [DeepSeek 11-26 实取存档](https://web.archive.org/web/20231126220121id_/https://www.deepseek.com/)解压后标题为 DeepSeek Coder，呈现产品入口、技术报告和隐私链接，不是 11-30 的 DeepSeek LLM 发表列表。12-01 近窗页面未恢复目标源，指定模型提交时钟也不证明当日发布。只在有明确同日作者技术正文或同期分发历史证据时重开。
- [Seed 年份接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)已按 US/CN 和 type 1/2 实查；US 论文返回 11 个对象、声明 12、无后页，窗口两侧实际日期为 Diffusion Glancing Transformer 的 11-29 BJT 与 PixelLM 的 12-04 BJT，本窗 0 仅限 11 个已有实体；CN 声明 12 无实体，博客两语种报告 0 仅限此入口。等待缺失对象及同期独立披露，不计全站为零。
- [TaskWeaver 官方发布表](https://github.com/microsoft/TaskWeaver#-news)明确项目 2023-11-30 发布，另写 2024-03-27 后才切换默认容器执行。[Microsoft Research 后续解释](https://www.microsoft.com/en-us/research/blog/taskweaver-a-code-first-agent-framework-for-efficient-data-analytics-and-domain-adaptation/)为 2024-01-11，不倒填当日运行时、权限或性能；同期报告和官仓发布同家族不重计。
- [EMMA 当前 Meta 论文条目](https://ai.meta.com/research/publications/efficient-monotonic-multihead-attention/)标 11-30，给出独立方法摘要；其 CDN PDF 请求未取得可核的当时附件。已有 [arXiv 2312.04515](https://arxiv.org/abs/2312.04515v1)为后续提交，不能补作同窗首发正文。本窗仅采用 SeamlessStreaming 公告的可见执行接口；EMMA 若恢复带日期正文，再就公式、公开日期与当窗同时翻译工作点定点重开，不重复计已有的 Streaming 发布。
