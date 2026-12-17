# 2023-11-12 Daily：来源发现与准入校准

- 本窗：北京时间 2023-11-11，UTC `[2023-11-10T16:00:00Z, 2023-11-11T16:00:00Z)`。执行：2026-12-11 10:36 +0800。当前仅初筛，不代表覆盖或独立复核。
- arXiv 12 分类的主题：语言架构与训练（CL/LG）、运行时和 GPU 并行（DC/AR/PL/OS/PF）、推理/规划/检索/协作（AI/IR/MA）、视觉语言与世界模型/VLA（CV/RO）。[同期 2023/24 公告表](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)规定周五、周六通常没有公告，含 New/Cross/Replace。相邻的美东周四 11-09 20:00 和周日 11-12 20:00 对应北京时间 11-10 09:00 和 11-13 09:00，窗内无名义批次；2023 假日表中 11 月仅 11-23。尝试 [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20231110&to=20231113&output=json)，Web 无法访问、curl TLS 失败（HTTP 000），不当作空榜。月榜只有月度粗粒度，不用其替代日榜，不使用 Catchup。需补查同期延期/异常依据；若恢复显示本窗异常排榜，只重开该批次。
- 机构初检：对 OpenAI、Anthropic、DeepMind、Google Research、FAIR 的官方域以 LLM/Transformer/generative/training/agent 和 11-10 至 11-13 日期作补检，输出主要为窗外结果，不能校验历史目录完整性。定位 [OpenAI DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) 11-06、[Anthropic Claude 2.1](https://www.anthropic.com/news/claude-2-1) 11-21，均窗外；前者正文有修改提示，但未核定一个 11-11 修订事件。
- 官方仓库默认分支在上述 UTC 区间用 GitHub commits API（`since=2023-11-10T16:00:00Z&until=2023-11-11T15:59:59Z&per_page=100`）定点补检：`QwenLM/Qwen`、`deepseek-ai/DeepSeek-Coder`、`PaddlePaddle/ERNIE` 返回空数组；`zai-org/ChatGLM3` 返回一个 merge。只代表这些分支的该查询，不代表所有 release、公告及其他分支。混元保持暂停，未请求。

## 首批拟准入及代表性排除

| 原件 | 处置 | 理由 |
| --- | --- | --- |
| [ChatGLM3 PR #239](https://github.com/zai-org/ChatGLM3/pull/239)，[合并提交](https://github.com/zai-org/ChatGLM3/commit/a3d15f9cca3bf0e0d0919c82d265e98c309360e3) | 拟准入纠错；尚未独立校准 | 官方 PR API 的 `merged_at=2023-11-11T07:11:51Z` 落窗。工具定义是结构化对象，但训练与推理传给模型的是渲染后的文本；该 PR 的单文件 diff 把原训练 demo 的无显式缩进 JSON 改成 4 空格缩进，理由是对齐推理侧。需核当时精确推理实现及前后序列化边界，不把 PR 动机当任务成功率证据。拟判断 TRAIN-SFT Ch29，分数待校准。 |
| [OpenAI DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) | 本次不收首发布 | 公告日期 11-06，不能因检索命中而移到本窗；页面提示的修订另需定点日期依据。 |
| [Claude 2.1](https://www.anthropic.com/news/claude-2-1) | 本次不收首发布 | 官方发布日期 11-21，不在本窗。 |

## 补回原件与停止位置

- [Wayback Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20231111120000) 找到 [2023-11-11 11:59:55Z 原榜](https://web.archive.org/web/20231111115955id_/https://arxiv.org/list/cs/new)，HTTP 200、1,003,959 字节，SHA256 `4b72a3ca799c7cf8f2a2569e6e008ecf2b41cb64ea0b71692e4a998e7e14d701`。dateline 仍为 Nov 10；512 项页面终点与 New/Cross/Replace 三个 Nov 10 标题、HTML 闭合均已查。该旧批次与同期时钟联合限定：本窗未见新常规公告；不重审 Nov 10 榜，也不据一次快照证明无任意非正常更改。
- [Google Research 2023-11 Blog](https://research.google/blog/2023/11/) 有服务器返回的日期卡片；在 11-10 至 11-14 两张相邻卡片之间没有 11-11。11-10 是健康研究基础设施，标题与作用范围已足以排除，不展开内容。Google 一般 Publications 的首公开/重要修订日期切片未恢复。[DeepMind 音乐生成公告](https://deepmind.google/blog/transforming-the-future-of-music-creation/) 为 11-16 线索，不是本窗；当前 Research 首页不能作定日覆盖。
- [智谱 Research](https://www.zhipuai.cn/zh/research) 为当前目录，不能重建 2023-11-11；同期仓库 PR 与模型发布仓的具名对读见报告 §4。[Seed 论文请求](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 给出 `total=12, has_more=false`，按 `ArticleMeta.PublishDate` 的相邻目录记录为 10-20 BJT（SALMONN）与 11-18 BJT（Make Pixels Dance），无 11-11；仅说明当前论文目录，不代替早期字节团队档案。
- [FAIR Research](https://ai.meta.com/research/) 可访问但未取得当年日期切片；[Kimi Blog](https://platform.kimi.com/blog) 返回当前前端壳；[文心博客](https://ernie.baidu.com/blog/zh/) 和 [MiniMax 博客](https://www.minimax.cn/blog) 未提供本窗可用的同期索引。MiMo 的[官方里程碑](https://www.mi.com/global/about/)把该模型系列发布列在 2025 年，历史时窗不适用；不据此排除其他小米研究。

**恢复点：** 主对话安排对首批 PR、代表性排除与 arXiv 时钟/快照结论独立初校。机构缺口见报告 §5；拿到原件时只重开对应入口。报告作者无 §6 签字。
