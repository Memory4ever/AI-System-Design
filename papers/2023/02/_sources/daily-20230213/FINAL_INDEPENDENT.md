# 2023-02-13 Daily：终审与原件补核

复核者：主线程（本日非作者、未修改报告或 Books）。原稿零候选、不写 Books 判断通过；作者应同步实际补取到的 CDX 状态后标记整日完成。

- 独立复算北京 02-12 来源自然日为 UTC `[02-11 16:00,02-12 16:00)`，纽约时间周六 11:00 至周日 11:00。周日美东 20:00 的例行发布属于北京时间 02-13 09:00，不能归入本窗。复取 [精确 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230211160000&to=20230212155959&output=json&filter=statuscode%3A200)本次实返 200 空数组，替代原 TLS 记录作为当前结论，但不作官网无内容的证据。
- [实际前件](https://web.archive.org/web/20230210105246id_/https://arxiv.org/list/cs/new)与[实际后件](https://web.archive.org/web/20230213210638id_/https://arxiv.org/list/cs/new) 本次均重取 HTTP 200，实际头 02-10 / 02-13，New/Cross/Replace 在原页分别闭合至 #440/#443，均为窗外旧/后批；只按公告头排除，不扫各条。重解析作者保存的 [注册原件](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-11T16%3A00%3A00Z+TO+2023-02-12T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)得 `total=0,totalPages=0`，仅补登记，非跨渠道或非例行活动保证。
- 独立检查不同类型来源边界：OpenAI RSS 的 1,492 项按实际区间解析为零；Google Atom 的一页确为空，Pubs 02-06、DeepMind 02-16 是非当窗题录；Meta Newsroom 重取 200 空数组，FAIR 02-12 回放首屏确实有目录/日期标签但不能据历史首屏确认日级覆盖，标签还出现晚于捕获的正式发表日期；Anthropic Research 03-09 与 Claude 03-14 是不同窗的具名边界。缓存 Seed 四类别的零仅限现可见入口。
- [GLM-130B](https://api.github.com/repos/zai-org/GLM-130B/commits?since=2023-02-11T16%3A00%3A00Z&until=2023-02-12T15%3A59%3A59Z&per_page=100)与 [ERNIE](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-02-11T16%3A00%3A00Z&until=2023-02-12T15%3A59%3A59Z&per_page=100)分别仍 403 限额，不绕过；不计零。未重启暂停的混元。具名日期排除的 [FAIR 页](https://ai.meta.com/research/publications/emergence-of-maps-in-the-memories-of-blind-navigation-agents/)只检查 02-01 元数据，Plus 地区开放没有独立工程增量，不扩到用户运营文章。
- 不主张每个机构的历史全部材料已列出。报告 §5 相应源须取得同窗原题录、可校验首公开日的具名精确版本或相关 API 实际可读，才重开缺口；没有正面材料可进入 Books。机械验证另于写回后检查。
