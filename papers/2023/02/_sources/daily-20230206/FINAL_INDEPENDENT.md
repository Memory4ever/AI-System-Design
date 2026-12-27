# 2023-02-06 Daily：非作者日级复核

复核者：02-21～03-02 切片作者（02-06 非作者，按协调者分配）。  
结论：通过

独立检查 [02-06 实际 V3 稿](../../06/README.md) 和[当天发现记录](DISCOVERY.md)。路径、题名和窗口均正确：北京 02-05 对应 UTC `[2023-02-04T16:00:00Z, 2023-02-05T16:00:00Z)`，即美东周六 11 时至周日 11 时。按 [同期公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L23-L44)，下一例行公告周日 20 时美东，即北京 02-06 09 时，窗外。

- 对 `/tmp/asd-20230206/list-start.raw`、`list-mid.raw` 重解析，两份 SHA-256 与作者记录相符，实际页内都是 Fri 3 Feb 2023，不以捕获日期代替公告。各有 New 269、Cross 40、Replace 147，同顺序止于 #456；独立检查了三类事件的整体日期排除，未将 456 条窗外旧记录当当天队列，也不打开其受限题摘。同期 CDX 的最后探查只返回已有捕获，不推定检查到窗口末的原页。`dc-exact.raw` `total=0` 只补证新登记端，不证明无非例行更版或全球首发。
- 分层核活动源：重新请求 OpenAI [官方 RSS](https://openai.com/news/rss.xml)，解析 1,492 条原 `pubDate`，转北京后本窗 0；解析本日 Google Atom 与 Meta Newsroom 原响应，分别 0 个 entry 与 `[]`；三者仅各自公开切片。复算 Seed 英语原目录 `/tmp/asd-febmar23/seed-US-1.raw`，11 条、`has_more=false`、最早 `PublishDate=1676822400000`（北京 02-20），不是当窗命中或全球首发；空地区回包不替代这份实际目录。后发线抽查通义千问官方 04-11 与小米发行材料第 3 页明确 2025-04 发布 MiMo，均仅排除具名路线；Moonshot 不把 GitHub 组织时间当公司成立或前身项目缺席证据。
- 分层核具名窗外与现实阻断：Anthropic [官方材料](https://www.anthropic.com/research/superposition-memorization-and-double-descent)为 01-05，与三月近邻回放均不能提供当窗索引；Google Pubs、DeepMind、FAIR 同窗 CDX 空及近邻超时不是覆盖；Z.ai、ERNIE 缓存确报 rate limit。DeepSeek 和 MiniMax 的具名同期目录缺失保留；暂停 Hunyuan 未查询。此复核不签所有机构无发布，也未给未取得的目录作题摘审阅。
- 无已确认当窗候选或采用命题；零候选及无 Books 改动支持通过，不能用来证明未恢复机构的目录零产出。重新运行 `python3 -B scripts/validate_research.py --report papers/2023/02/06/README.md` 通过当前进行中结构，`git diff --check` 对本日路径无问题；机器校验不承担上述语义判断。

作者回填时移除 §5 的「尚可执行：非作者日级复核」，把「本窗外部保留项」明确标成「本窗终态保留项」，保留不用于正面证据、不进入 Books、不支撑无遗漏及逐源重开条件。再填 §6 及运行完成状态校验；本回执不代作者改正文或共享文件。
