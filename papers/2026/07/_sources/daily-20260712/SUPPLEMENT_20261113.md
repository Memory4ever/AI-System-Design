# 2026-07-12 遗漏补查

## 授权、真实启动与范围

本轮用户授权固定 279 份已有 2026 Daily 只补遗漏；本文件只处理 `2026-07-11 ～ 2026-07-11` 北京时间自然日，不搬移启动候选，不改旧小时窗，不扩 Weekly、Live、2025 或缺失 Daily。

作者：`/root/jul12_supp_author_nov13`；唯一非作者 reader：`/root/jul12_supp_author_nov13/jul12_sole_reader`。reader 仅维护 [REVIEW](REVIEW_20261113.md)，没有第三技术复核。开始时重读磁盘 AGENTS、现行研究/来源/Report 合同、Prompt、ROADMAP；State 仅取本日路由。未读取其他日期方法或用旧 Weekly 反推本日。

2026-11-13T18:03:49+08:00 起读，原 README SHA256 为 `49252b8c7b7fa671d65783066f2760d6fcdd9bc10a668390aa4bf80e63b3fbeb`。[真实 baseline](BASELINE_20261113.md) 保存后 `cmp` exit 0、SHA 同值；旧候选为 0，旧小时窗与整个旧 §4 原块冻结。未 stage、unstage、commit 或 push。启动工作区有 33,212 条 status 行，本轮不清理、不代管。

## 来源执行与实际停止点

执行区间：2026-11-13T18:03:49+08:00 起；下述原件本轮取得。`.gz.b64` 为原响应 gzip 后 base64 文本，可用 `base64 -D <文件> | gzip -dc` 读回；DeepMind RSS 的 HTTP body 本身 gzip，需再解一层。已逐份解码核验，无损坏文件。`SUP_WEB_*.json` 是浏览工具实际返回片段，未声称它们都包含页面全部行；正文缺片优先由另外保存的完整响应承担。

| 来源 | 本轮入口、实际停止范围 | 判断与限制 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)→[官方完整 RSS](https://openai.com/news/rss.xml)，[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_openai_20261113.gz.b64)，1,385 items 仅作导航元数据；目标日前后的 Jul10 07:00Z 与 Jul14 连续夹定，无 Jul11 BJT 项 | 所取 RSS 范围无本窗事件；不外推未列渠道。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 首屏到 Sep17，`?page=3` 实际响应与首屏同 SHA，故无效；再按该页面公开 [listing JS](SUP_RAW_anthropic_listing_js_20261113.txt) 的模块792145，恢复 `/listing/research/default/2`；[第2页原JSON](SUP_anthropic_p2_20261113.json) 24 posts、Sep09→May27，Jul13 values 与 Jul09 robotics 夹窗。[第3页](SUP_anthropic_p3_20261113.json)首项May25，仅确认越界即停，不审窗外方法 | 真实分页片段无本窗项；不把首屏 hasNextPage 当读完。 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 的[100-item原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_deepmind_20261113.gz.b64)，Jul13/Jul03夹窗；[Research Blog 第3页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_google_blog_20261113.gz.b64)读到Jul22，再[第4页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_google_blog4_20261113.gz.b64)Jul15/Jul09夹窗，已达Jun10即停；[Publications年2026原响应](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_google_pubs_20261113.gz.b64)仅年级字段，没有历史首次公开日 | Blog/RSS本窗无项；Pubs历史日级切片受阻，单列外部保留，不把全年论文变队列。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)浏览提取0行，[本轮原HTML](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_meta_20261113.gz.b64)是动态现行产品页、无可恢复目标日事件日期；[具名日期辅助检索](SUP_WEB_E_20261113.json)未得目标记录 | 历史日级目录外部保留，不授零发布。 |
| SRC-QWEN | 旧站明确迁往[qwen.ai](https://qwen.ai/)；新Research/Blog浏览无可读行；[公开p_layout模块39759](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_qwen_layoutjs_20261113.gz.b64)实际给 `/api/page_config?code=`，恢复 [research.research-list](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_qwen_pageconfig_20261113.json)60条最晚2025-12-23、[news.news-list](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_qwen_newsconfig_20261113.json)17条最晚2025-04-28。通用config与default retrieval空数组另保[原件](SUP_RAW_qwen_retrieval_20261113.gz.b64)，不当2026覆盖 | 2026迁站历史研究切片仍缺；不是源不存在，也不是0发布。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)→[完整Change Log](https://api-docs.deepseek.com/updates/)，[浏览原件B/D/E](SUP_WEB_E_20261113.json)；Jul31/Apr24相邻日期，轻量检查所露相关发布/变化说明 | 所取官方研究/发布入口无本窗项；不扩普通代码commit。 |
| SRC-MOONSHOT | platform旧Blog最晚2025不能证明2026；恢复[真正研究目录](https://www.kimi.com/blog/)，[原片D](SUP_WEB_D_20261113.json)，Jul16 K3/PerceptionBench 与 Apr20 K2.6 夹窗。特别旧K2 `2025-07-11`不是本窗 | 真目录无本窗项；未将旧platform页授为完整覆盖。 |
| SRC-TENCENT-HUNYUAN | 继承明确未解除的 CUA Stop，**本轮未访问、未恢复、未换 browser/API 或他人绕行** | 仅精确历史目录片段外部隔离；不定性URL或论文内容违规。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)，[C原片](SUP_WEB_C_20261113.json)首查所露日期Aug14/Jun16夹窗；[官方发布说明](https://docs.z.ai/release-notes/new-released)补入口未提供新的目标事件 | 所露研究/发布范围无本窗项；不遍历无关历史版本。 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research)与[Publication](https://seed.bytedance.com/en/public_papers)，[C原片](SUP_WEB_C_20261113.json)；Blog Jul20/Jul07，论文Jul23/Jul06夹窗，窗口外部分不逐项关单 | 两所露目录无本窗项；不迁EdgeBench或MSQA既有事件。 |
| SRC-BAIDU-ERNIE | 旧Blog现跳主页→[真正Research](https://ernie.baidu.com/research/)，[完整原HTML](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_ernie_research_20261113.gz.b64)，Nov05/May09夹窗，枚举日期共19个 | 所露研究目录无本窗项；不是拿首页6个精选代替真正目录。 |
| SRC-XIAOMI-MIMO | [首页Paper/Blog](https://mimo.xiaomi.com/)，[公开paper8数据](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_mimo_home9712_20261113.gz.b64)最晚Jun29；[Blog15显式列表](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_mimo_home8557_20261113.gz.b64)只恢复日期元数据，[16 URL记录](SUP_MIMO_BLOG_DATES_20261113.jsonl)含同TTS产品别名、不当16家族。无日期V2.6进一步按公开9431→iframe [原正文](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_mimo_26_article_20261113.gz.b64)恢复 `2026-09-22`；材料R&D仅题义即可范围外 | 该目录所露本窗0项；日期/范围判断不等于审了窗外方法。 |
| SRC-MINIMAX | [英文Blog](https://www.minimax.io/blog)、中文Blog跳[minimax.cn](https://www.minimax.cn/blog)，[C原片](SUP_WEB_C_20261113.json)Jul31/Jun09夹窗；Agent Tech Blog跳[Code Research](https://code.minimax.io/docs/techblog)，所露最早Sep19 | 所露入口无本窗项；最早Sep19不反证旧Agent历史内容，未将整站现页外推到所有旧渠道。 |
| SRC-ARXIV | [官方Availability原HTML](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_RAW_arxiv_schedule_20261113.gz.b64)核实Sun–Thu 20ET常规公告，Jul11 BJT为周五中午→周六中午EDT，无该批次。合法 `client-id=arxiv.content` 按Jul10 16Z→Jul11 15:59:59Z的 [registered](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_DATACITE_registered_20261113.json)/[created](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_DATACITE_created_20261113.json) 各total0、page1已止；[邻日total1062正控](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260712/SUP_arxiv_positive_20261113.json)仅核筛选参数有效，不加载前日研究。CL月列表1833只是宽NAV，未转逐项题摘队列 | 没有常规目标日新公告批次/本查询新登记线索；不声称全球首次公开或排除全部off-schedule渠道。未用提交日替代公开日。 |

关注主题按ROADMAP限定为模型/Transformer/MoE与训练优化、推理状态/执行与GPU系统、多模态生成/World Model/VLA、RAG/Memory/Agent可靠性。不因整类月表存在就逐篇关闭。目标日没有常规arXiv公告，故没有把前后批次迁入目标日重新题摘。ICML日程辅助命中只列会议举办/报告日期，不是新公开论文批次；未因此触发全会议扫描。其余按需源未触发。

## 首批校准、排除与候选

唯一reader R2已实核OpenAI完整RSS、Kimi真目录、DataCite空响应及CL仅NAV、日界与schedule。无窗内拟项或窗内明确贡献前排除，故不虚造准入样本、评分或Methods审阅。第二批真实分页与元数据片另交同一reader；最终日级与保存后签字以REVIEW为准。

本轮确定新增候选 **0**，启动旧候选 **0**，评分 **0**，证据审阅/Books新采用 **0**。具体导航排除例：Kimi-K2是2025年7月11日，不是2026；MiMo-V2.6官方iframe为Sep22，均只窗外；MiMo新材料R&D题义为领域应用、按ROADMAP AI for Science暂缓；ICML会议议程日期不等于论文首次公开或实质修订。未把这些项目列为当窗候选，也未到其他日期继续处理。

旧 `official-arxiv-first-public-owner-receipt-v1.json` 内7个转移线索及其中created=actual announcement措辞不作为本轮日期依据；旧queue的0也不替代本轮来源收集。用户要求不搬已有归属，本轮没有重放旧转移。保留这些原件，但不依赖旧created推断。

## 外部终态保留与采用边界

五个来源历史片段：Google Publications目标日首次公开列表；Meta Research历史日级切片；Qwen新站2026研究/发布历史；未解除的Hunyuan CUA Stop；MiniMax旧Agent Tech Blog在当前Code Research目录之前的历史段。前三已检查现有原始入口与有界补检但未恢复必要历史切片；MiniMax当前目录最早Sep19不能证明Jul11旧Agent内容不存在，按同一reader第二批校准补入隔离。不用现页/空响应/搜索零命中断言这些片段当日零发布；Hunyuan不重试或绕行。均不支持候选、Books、Coverage正面通过、全渠道无遗漏或安全/性能保证。

重开条件：相应官方目标日历史列表/有真实公开日期的官方材料，或准确可用的2026公开研究查询；Hunyuan必须先精确限制解除/合法继续条件明确，不能仅因用户自行导航而恢复。只重开受影响片，不重审有效RSS/日期或扩至整月。没有已知潜贡献论文因这些缺片被偷改为排除；也不把普通未读工作改称外部受阻。

Books决定：本轮无通过贡献准入的新增材料，无长期机制增量需要比较/写入，Books **No Change**；这不是对五个缺片授予Books Gate通过。没有具体owner写位请求，不改Books/共享State/索引。

## 作者验证（DAY前）

`python3 scripts/validate_research.py --report papers/2026/07/12/README.md` exit0（1 V3）；本日限定working及cached `git diff --check` exit0。README与本记录34个局部文件引用缺0；包含标题的整个旧§4为131 bytes，仍在当前README连续逐字存在，旧小时窗未改。52份本轮作者基线/原件/补查记录另逐份执行 `git diff --no-index --check /dev/null <file>`，无空白问题。不据此声称全仓或全cached无问题，也未修改index。机器检查不代替独立语义验收。
