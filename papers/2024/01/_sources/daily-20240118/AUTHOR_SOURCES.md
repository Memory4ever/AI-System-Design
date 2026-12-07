# 2024-01-18 Daily｜机构与工程实见

窗口 2024-01-17 北京时间，仅记本日复取或本日具名原件。响应暂在 `/private/tmp/asd-author0118/`。无独立验收声明。

## 机构来源的已核边界

| 来源 | 本次实见与限制 |
| --- | --- |
| OpenAI | 直接取[01-18 16:58:39Z](https://web.archive.org/web/20240118165839id_/https://openai.com/research)与[01-10 11:05:28Z](https://web.archive.org/web/20240110110528id_/https://openai.com/research)完整历史默认页，取代先前只得 65,536 字节停点。两者标题为 Research index、卡片 20/168、最新 2023-12-14，限 Research 目录，不覆盖其它渠道。 |
| Anthropic | [01-19 Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)前两条 01-14 与 12-07；[01-17 11:08:19Z News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)从 gzip 正确解码，第一、二条为 12-19 与 12-07；按 CDX 再取 [01-19 23:42:41Z News](https://web.archive.org/web/20240119234241id_/https://www.anthropic.com/news)，在 12-19 前多了 01-14，仍不含 01-17。只结算可见列表及捕获点。 |
| Google | [Research 一月博客](https://research.google/blog/2024/01/)实际可见日 08/11/12/18/23/26/31；[2024 论文目录](https://research.google/pubs/?category=2024&sort=publication__year)实际前端只按年，不能代替日切片。DeepMind [p6](https://deepmind.google/research/publications/page/6/) 末条 01-17 Async Local-SGD、前一条 01-20；[p7](https://deepmind.google/research/publications/page/7/) 首条 01-17 E3x、下一条 01-16。E3x 同原榜 N353，不重复。独立的 [AlphaGeometry 作者博客](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry/) 与 [Nature 出版原件](https://www.nature.com/articles/s41586-023-06747-5) 属同家族；Nature HTTP 200 完整正文，正文及 Version of record 同为 01-17，Issue date 为 01-18。 |
| Meta/FAIR | 实取论文搜索 p19/20/21。[p20](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20) 日期夹界为 01-18 两条光学稿、随后 01-09 W4A16，p19 尾 01-25，p21 更旧。[当前 Blog p14](https://ai.meta.com/results/?content_types%5B0%5D=blog&page=14)同时显示 2024-04、2022、2023、2021，p11–15 不能靠页码夹住精确日；实际重取旧 Blog 精确 CDX 01-12–23 回 200 空索引，取代此前 TLS 失败。须同期可定日 Blog 索引或作者原件，不从论文切片推全站。 |
| Qwen | Qwen 与 Qwen-VL 公共主线同窗 HTTP 200 空数组；Qwen-Agent 工程新增见下。旧首页与 Blog 精确 CDX 在 01-12–23 重取均 HTTP 200 空索引（不是 TLS 失败停点），需同期官方博客/技术发布原件才能恢复该侧。 |
| DeepSeek | MoE、LLM 与 Coder 公共主线同窗 HTTP 200 空数组。HF [Base 卡历史](https://huggingface.co/api/models/deepseek-ai/deepseek-moe-16b-base/commits/main)最后近窗记录 01-12，[Chat 卡历史](https://huggingface.co/api/models/deepseek-ai/deepseek-moe-16b-chat/commits/main)从 01-12 直接到 02-05。旧首页 01-12–23 精确 CDX 仅回 01-13 13:41:35Z，下载 1,232 字节无事件正文。需当日官方公告、模型确版或同期日索引；主线与卡片不代替全部公开事件。 |
| Moonshot | [开放平台 Blog](https://platform.kimi.com/blog)最早可见 2024-05-29，[更新日志](https://platform.kimi.com/docs/changelog)最早 2024 年 4 月；按组织真实仓名 [MoonshotAI-Cookbook](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook/commits?since=2024-01-16T16%3A00%3A00Z&until=2024-01-17T15%3A59%3A59Z) 与 [旧站仓](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?since=2024-01-16T16%3A00%3A00Z&until=2024-01-17T15%3A59%3A59Z)重新取样，同窗均 200 空数组，原 404 不作证。[01-18 13:42:34Z 旧站](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)下载实为 2,287 字节应用壳；需同期官方技术页或可读发布回放。 |
| Z.ai | 同窗 ChatGLM3 主线 2 commit 合成 1 个 PR。[#761 元数据](https://api.github.com/repos/zai-org/ChatGLM3/pulls/761) 01-17 11:00:05Z 合入，[确切文件](https://api.github.com/repos/zai-org/ChatGLM3/pulls/761/files)只有中英文 README：改叙 GLM-4 宣布、列 API 功能/型号、预告重写微调；不含 API schema、实现、模型制品或微调写入。[研发者回溯](https://ai.lib.tsinghua.edu.cn/node/91)明确公布日为 01-16，不能把 01-17 文档同步认成首发。Research 旧址 01-12–23 200 CDX 空索引；须恢复当日 Research 日表或确切独立 API 版次，晚版不替代。 |
| Baidu | [千帆 2024 年 1 月模型更新](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)正文 8 项，邻界 01-19 ERNIE Lite 响应头、01-12 ERNIE 3.5/4.0 的 tool_choice；无 01-17。ERNIE 主线同窗 HTTP 200 空数组。另取 [技术博客](https://ernie.baidu.com/blog/zh/)和[研究目录](https://ernie.baidu.com/zh/research/)现行无法还原该月日表；技术博客精确 CDX 01-12–23 回 200 空索引，不用产品表排除其它发布。须同窗技术稿或官方日期较早的索引。 |
| Seed / MiniMax | Seed 实见分页见下。MiniMax [中文动态](https://www.minimax.cn/news)、[英文 Research](https://www.minimax.io/blog)现行页不提供同窗切片；[01-12 06:51:54Z 的旧主页](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)只有 379 字节备案壳；公开仓排序始于 2025-01-14 MiniMax-01。缺可读同期正文或日表，保留不判零。 |

### 异步 Local-SGD 日期隔离

[DeepMind 机构条目](https://deepmind.google/research/publications/66535/)署 01-17、带实质摘要（天真异步方案因梯度陈旧使收敛步数增加，作者尝试延迟动量和按 worker 性能选择本地步数），但按钮正文都指 arXiv。该 [v1](https://arxiv.org/abs/2401.09135v1) 01-17 11:17:04Z 是提交；[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2401.09135) 01-18 03:12:59Z，[后继 01-18 原榜](https://web.archive.org/web/20240118050338id_/https://arxiv.org/list/cs/new)确为 New #250（仅作单项日期核验，不派生下一日报）。关联仓创建时间不证历史公开。先记本窗看到的机构署期摘要，不纳入本窗全文候选；须同日已可公开取用的独立正文、可公开验证的带时间作者发布或同期回放再重开。

### Qwen-Agent 具名原件

- [确版 dd9e498f](https://github.com/QwenLM/Qwen-Agent/commit/dd9e498fe0d2d68b0047d941e95af123022303b1)的 committer 09:17:49Z 只作定位；[01-17 09Z GH Archive 原片](https://data.gharchive.org/2024-01-17-9.json.gz)实查 GitHub 公共 PushEvent `34888654003`，`created_at=2024-01-17T09:18:34Z`，`public=true`，`ref=refs/heads/main`，head 同 SHA，before 为 `3bf984d8b767c66cd92e4ece298730a8cd7c28be`。这才是本窗公开事件依据。前者有实质差分，before 的中英文 README 只改推荐模型，单独排除。不把 200 空 PR 响应当不存在公开事件。
- 准入提议：从调用方给现成知识串，变为 Assistant 初始化时把声明的 PDF 入 Memory，再按当次用户文本在该文件集内检索、拼接引用；普通文档输入解析和任务读路分开。对照 `qwen_agent/agents/assistant.py`、`qwen_agent/memory/memory.py` 受影响段；文件类型支持是当前有限合同，不外推授权、隔离、cache 正确性或硬 token 界。若准入，只核已配置文档集、索引/请求读与参数名对齐，不跑外部请求或构造利用。

### Seed 分页实体与恢复条件

从[官方 Papers 前端](https://seed.bytedance.com/en/public_papers)脚本确认实际 `x-tt-locale`，本日用 `US`/`CN` 分别重查 [论文与博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&order_desc=true)（`article_type=1/2`，跟随服务返回的 0/20/40 游标）。英文论文真实 19+18+10=47/52，最早 01-19 [Depth Anything](https://arxiv.org/abs/2401.10891) 是视觉深度估计，下一条 02-23 [MegaScale](https://arxiv.org/abs/2402.15627) 是分布式训练；中文论文三个响应都没有实体列表。英文博客 2/31、中文 2/43，是 10-11 清华 AIR 大模型中心与 12-12 北大大模型系统软件实验室的两种语言，不计成当日成果。后续游标响应含终页均无列表字段；不能将它们作零实体的证明。当前[官方 Research](https://seed.bytedance.com/en/research)和 Papers 不提供独立的历史日清单，Papers 精确路径 01-12–23 的 200 CDX 空索引也不是没有发布。需要同期日期目录、缺页的实际原始响应或同期官方技术稿重开。
