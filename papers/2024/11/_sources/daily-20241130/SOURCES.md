# 2024-11-30 Daily：原始来源与筛选

执行：2026-12-02（+08:00）。只查北京时间 2024-11-29，主题为基础模型、训练/推理/平台、多模态与 Agent。机构索引或搜索只定位原件；不是逐个审阅当期媒体条目、仓库提交或任意学科。未进行每周来源扫描、Catchup 或跨日研究外推。

## arXiv：先查是否有本窗公告

- 窗口 `[2024-11-29T00:00:00+08:00, 2024-11-30T00:00:00+08:00)` = `[2024-11-28T16:00:00Z, 2024-11-29T16:00:00Z)`，即美东 11-28 11:00 至 11-29 11:00（EST）。[2024 当期官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)说明通常周日至周四 20:00 公告，列出周四 11-28 为顺延假日；周五无例行公告。唯一通常会落入本窗的美东周四 20:00（北京时间周五 09:00）因此没有例行批，规则适用于 New、Cross、Replacement 及公告类事件。
- [Web Archive 保留的官方 CS 页面](https://web.archive.org/web/20241129010043id_/https://arxiv.org/list/cs/new)抓取标签为 2024-11-29 01:00:43 UTC，解压正文 SHA-256 `9834845fd89c9c93ec00c7e31a163da1fcee860d333d692e77afd97d2794c701`，页眉是 `Thursday, 28 November 2024`，其中 New 显示 407 of 407。记录该数字只为识别旧批，不是本窗原始命中。抓取日期不能替代页眉或公告归属。
- [DataCite 日期范围查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-11-28T16%3A00%3A00Z%20TO%202024-11-29T16%3A00%3A00Z%5D&page%5Bsize%5D=10) 使用 `client-id=arxiv.content`、`query=registered:[2024-11-28T16:00:00Z TO 2024-11-29T16:00:00Z]`、`page[size]=10`；响应 `meta.total=0`、`meta.totalPages=0`、`data=[]`，包含右界但无返回。同法前一自然日的对照结果为 `meta.total=926`。只作登记旁证，不用来证明修订全集、每篇实际公告时刻或站外首发。
- 在公告日这一步关闭本窗例行批的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 主线发现；没有把提交日期或相邻批次全部摘要建立为本窗筛选任务。

## 机构入口与停止点

| 来源 | 实际停点和原始依据 |
| --- | --- |
| OpenAI | RSS 解析 1,434 个含日期 items，在北京时间 2024-11-21 18:30 至 2024-12-04 18:00 近邻间，无 11-29 feed 项；不把两侧条目放进窗内筛选。 |
| Anthropic | 两个 [11-29 UTC](https://web.archive.org/web/20241129235416id_/https://www.anthropic.com/news) 和 [12-01 UTC](https://web.archive.org/web/20241201010440id_/https://www.anthropic.com/news) 官方 News 页面存档均解析到 83 个卡片链接，解压正文 SHA-256 分别为 `747682366df797ede3d8d007c52f2809daaf17b232f9c760c9db58ad69497aff` 和 `3e97e9c04f5186087c96da20bfec9e7e063ed35aba892b0362831ed1790ba2df`；各自最靠前的内嵌 `publishedOn` 为 11-26 16:00Z、11-25 15:50Z、11-22 13:00Z。快照时刻跨过本窗结束，但目录不代替全站；单用 `site:anthropic.com/research` 与 11-28～30 的模型/Agent/可靠性补检，无具名原件进入审阅。 |
| Google | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 12-04 的 Board Games/Planning 条目紧邻 11-26 Latent Multi-Hop Reasoning；[Google Research 2024 博客](https://research.google/blog/2024/) 中 12-04 视频 masked autoencoder 之后为 11-25 三条。其 [Publications](https://research.google/pubs/) 和 [DeepMind News 的当期切片](https://deepmind.google/blog/page/8/) 限域检查模型、训练、推理、多模态及 Agent，未找到当日具名技术首发。不以语义搜索确认更早正文。 |
| Meta | `global_search/?page=11` 可见日期跨 12-12、12-11、12-10、11-20，`page=12` 从 11-20 延至 10 月；`blog/?page=12` 返回当前页面而无历史日期切片，独立复核改用[12-02 存档](https://web.archive.org/web/20241202065153id_/https://ai.meta.com/blog/)恢复当期博客，最晚可见 11-22。对 `ai.meta.com` / `about.fb.com` 的 11-28～30 FAIR、Llama 和生成模型首批结果查官方原件，未取得有本窗日期的新稿；不声称 Research 全站归档。 |
| Qwen | 44 条 RSS items；最近之前的 QwQ 是 `Thu, 28 Nov 2024 00:00:03 +0800`，较早还有 11-15；本窗未见条目。 |
| DeepSeek | 官方 API News 侧栏直接相邻的 11-20 R1-Lite 与 12-10 V2.5-1210。按近邻日补查 deepseek.com / github.com/deepseek-ai 的模型、训练与推理效率，无具体 11-29 官方材料。不要把 2023 年 11-29 的发布或 2024 年 R1-Lite/后来 R1 混入。 |
| Moonshot / Kimi | [Blog 原始变更页](https://platform.kimi.com/blog/posts/changelog) 可见 11-04 Context Caching 放开、下一个小节 12-02 资源/账户调整。公开 API 的 `q=org:MoonshotAI created:2024-11-28..2024-11-30` 成功返回 `total_count=0`；仅查新增公开仓库，不能说明既有项目没有改动。 |
| 腾讯混元 | 用户暂停整源及不可分材料；没有搜索、访问或镜像恢复。 |
| 智谱 | 首查 [Research](https://www.zhipuai.cn/zh/research) 当前有排序目录首屏，没有可用的 11-29 历史页面。用可核的活动、作者稿及后续官方披露定点核验，见下节。 |
| Seed | [日历年目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，`x-tt-locale: US`；`article_type=1` 首批可读 19 条，`PublishDate` Unix 毫秒换北京时间，较近的 FullStack Bench 为 12-03，DiG 为 11-26，后页 20 首条 10-02。博客 `article_type=2` 首批只返回 12-12 与 10-11 两条；`page_token=20` 无记录、`has_more=false`，停止。只判目录标签，不替代论文首公开。 |
| 百度文心 | [千帆历史变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 提取 `h2 id=2024年11月` 至下一月，11-29 只有一个平台 API 事件；11-28 的 SFT 数据流、训练配比、TPM、checkpoint 配置不移窗。当前 ERNIE 博客及仓库仅作目标日补检。 |
| 小米 MiMo | [小米 2025 年一季度披露，第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 说明 2025 年 4 月推出 MiMo，指定源对本历史窗不适用。 |
| MiniMax | 技术博客中英文与 Agent 技术页均能打开，未取得覆盖 2024-11-29 的日期切片。公开 API 的 `q=org:MiniMax-AI created:2024-11-28..2024-11-30` 成功返回 `total_count=0`。同时限域核语言架构、生成、Agent 的厂商资料，找到 [Video-01](https://www.minimax.io/news/video-01) 的旧发布与 [2025 MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 等窗外原件；没有目标日版本原件。 |

## 具名线索与处置

| 事件或材料 | 时间和筛选决定 |
| --- | --- |
| 智谱 GLM-OS、AutoGLM 与 GLM-PC 内测 | [活动文](https://www.zhipuai.cn/zh/news/68) 的网站日期字段为 `2024-11-28T07:38:03.621Z`，不能当 11-29 活动的发生时间；[12-30 官方回述](https://www.zhipuai.cn/zh/news/76)明记 GLM-OS 概念及两个 Agent 产品在 11-29 发出。新闻介绍手机跨 App、长序列和 PC 端的定时/后台场景，也明确初版仍需要精确指令；这是产品覆盖面和试用边界，没给新模型策略、状态/权限机制或失败恢复的验证，不以一次演示推出普遍可靠性。 |
| AutoGLM / CogAgent 归属 | [AutoGLM v1](https://arxiv.org/abs/2411.00820v1) 的语义计划与视觉执行分离早于本窗，已有 [2024-11-06 Daily](../../06/README.md#autoglm-autonomous-foundation-agents-for-guis) 审阅；不重列同事件。[12-30 公告](https://www.zhipuai.cn/zh/news/76)里的 CogAgent-9B-20241220 权重与技术说明是后续节点，不回填为 11-29 机制，未据此确认两版本内部等价。 |
| 千帆模型支持发现 API | [2024 年 11 月变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 11-29 行为支持模型清单查询；[现行接口说明](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Pm42cuaaw)仅用来印证目的，不拿 2025 年更新的字段重建 2024 精确合同。本窗可知的是客户端发现模型能力，不是调度、兼容条件、质量/代价或失败处理变化。 |

暂停材料不做身份、主张、原件或镜像推断；AI for Science 不加入本次主题切片。
