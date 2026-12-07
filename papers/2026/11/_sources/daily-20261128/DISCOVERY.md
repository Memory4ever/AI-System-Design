# 2026-11-28 Daily：来源检查与排除依据

窗口：北京时间 2026-11-27；检查时间：2026-11-28T11:28:40+08:00。只检查每日来源和本窗有具体线索的入口，不运行周级来源组。

## arXiv 公告

[官方节日安排](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/)说明美国东部时间 11 月 26 日（周四）无公告：该批正常公告时间对应北京时间 11 月 27 日 09:00。排期受影响的已接收稿件安排于美国东部时间 11 月 29 日 20:00（北京时间 11 月 30 日 09:00）公布，实际公开仍以对应公告为准，不在本窗预录。

| 主题 | 核验入口 |
| --- | --- |
| 大模型架构、上下文、训练、推理、评价及分布式运行 | [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-27)、[cs.LG](https://arxiv.org/catchup/cs.LG/2026-11-27)、[cs.DC](https://arxiv.org/catchup/cs.DC/2026-11-27)、[cs.AI](https://arxiv.org/catchup/cs.AI/2026-11-27) |
| 多模态基础模型、World Model、VLA | [cs.CV](https://arxiv.org/catchup/cs.CV/2026-11-27)、[cs.RO](https://arxiv.org/catchup/cs.RO/2026-11-27) |
| 加速器、编译、运行时及测量 | [cs.AR](https://arxiv.org/catchup/cs.AR/2026-11-27)、[cs.PL](https://arxiv.org/catchup/cs.PL/2026-11-27)、[cs.OS](https://arxiv.org/catchup/cs.OS/2026-11-27)、[cs.PF](https://arxiv.org/catchup/cs.PF/2026-11-27) |
| RAG、记忆检索及 Agent 协作 | [cs.IR](https://arxiv.org/catchup/cs.IR/2026-11-27)、[cs.MA](https://arxiv.org/catchup/cs.MA/2026-11-27) |

12 页原始 HTTP 200 响应均显示目标日期 `Fri, 27 Nov 2026`、`Total of 0 entries` 和 `No updates`，没有后续页或待览标题。首次公开、交叉列入和修订均没有当期条目。这不是从网页请求失败推断零命中，也不证明同日没有作者在其他渠道独立公开。

## 本窗代表性排除与归并

公开搜索只作定点补检，实际查询包括 `site:deepmind.google 2026 November 27 November 26 research DeepMind publication`、`site:deepseek.com 2026 November 27 DeepSeek report research release`、`site:openai.com "Private Intelligence" "2026" DevDay November 27`。只读首批返回，并以具名候选能否回到目标日的一手正文或制品为停止条件；未翻搜索分页，也未以搜索命中数作机构的覆盖计数。

| 线索 | 原始依据与处置 |
| --- | --- |
| OpenAI Private Intelligence | [DevDay 原始回顾](https://openai.com/index/devday-2026-recap/)已披露；[当前 alpha 页](https://openai.com/business/private-intelligence/)未提供本窗的新开放合同或具日期的机制发布，不重计。 |
| Claude Code v2.1.332 | [GitHub 发布](https://github.com/anthropics/claude-code/releases/tag/v2.1.332) `2026-11-25T01:32:14Z`，发布时间不属于本窗。 |
| Pydantic AI v2.77.0 | [GitHub 原始发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) `2026-11-27T23:32:31Z`、[PyPI](https://pypi.org/project/pydantic-ai/2.77.0/#files)首个 wheel `2026-11-28T00:01:23.305578Z`，均为北京时间 11 月 28 日，不与本窗 2.76.0 混合。 |
| NVIDIA Test-Time Baking | [arXiv v1](https://arxiv.org/abs/2611.17331v1)与[作者项目](https://test-time-baking.github.io/)核对同一工作；v1 已见于 [11 月 13 日 cs.CV 公告](https://arxiv.org/catchup/cs.CV/2026-11-13)，本次未找到可归属的正式修订或新制品事件，不按传播日期重列。 |
| Transluce PosteriorBench | [作者评估入口](https://transluce.org/research/evaluations)的 11 月 24 日文章与[11 月 20 日官方 cs.LG 公告](https://arxiv.org/catchup/cs.LG/2026-11-20)是同一家族；未找到 11 月 27 日独立评价协议增量。 |
| Railtown AI | [发行方公告](https://www.newsfilecorp.com/release/326088/)实际在本窗；只承诺以后提供基于历史 Agent 执行数据的模型试验入口，无重放合同、评价者、对照或可采用的系统边界。按贡献关闭，不是按日期排除。 |
| Sand.ai / OCRia-1 | [Magi-2 Preview](https://sand.ai/blog/magi-2-preview) 8 月 5 日；[Magi-2](https://sand.ai/blog/magi-2) 11 月 24 日；[OCRia 论文](https://arxiv.org/abs/2611.00092) v2 11 月 9 日提交，已核作者模型卡最近更新也早于本窗。仅定点追溯具名线索，未运行周级扫描。 |
| 同一家族的渠道和小版本 | 按日报 §4 归并 Qwen SDK 内嵌 CLI、Kimi CLI/Desktop canary 同提交段及 openset 连续修复；未对 Nightly、产品复述或包装变化重复评分。 |

程序化日期目录与原始发布只用于定位事件；主题贡献、状态所有权、选用机制和限制以[报告](../../28/README.md)为准。未扫描一般 API 运营事件、二手榜单、无技术资料的产品通稿或已关闭的用户停查入口。
