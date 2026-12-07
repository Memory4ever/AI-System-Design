# 2025-02-16 Daily：发现与筛选原始依据

取源执行：2026-12-02T15:06:00+08:00。报告窗口仅 2025-02-15（Asia/Shanghai）；邻接原站日期只用于界定索引，不拿搜索结果时间或 GitHub 仓库创建时间当作材料公开日。按模型架构、训练、推理执行/内存、Agent、生成与多模态主题查表内每日源；不读旧 Weekly 或其他 Daily，不进入 AI for Science。核对同一候选的 KTransformers v0.2.1 精确身份，不做跨日批量复用。用户暂停项未查询、取原件或镜像。

## arXiv 公告边界

- [2025-01-06 版 arXiv 官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：US Eastern 周四后下一例行批次是星期日晚；2025-02-15 北京时间是周六，本窗横跨 US Eastern 周五至周六，不含例行公告。所用日程约束是公开批次，不是提交时间筛选；日程不单独排除特别公告或独立发布。
- 定点检查 [官方 cs/new 快照 A](https://web.archive.org/web/20250215000533id_/https://arxiv.org/list/cs/new) 和 [快照 B](https://web.archive.org/web/20250217002749id_/https://arxiv.org/list/cs/new)，两份 HTML 的 SHA-256 均为 `fedfb104363e0465376f0743815be7abdc54a1bcc6e7e572bba834070a783bfc`；页头均为 `Showing new listings for Friday, 14 February 2025`，页面的 New / Cross / Replacement 均挂此页头。到三段标题停止，不读上批论文，不把快照观测时刻当公开日。
- [CDX 核验](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250215000000&to=20250217235959&output=json&filter=statuscode%3A200)：UTC 02-15、02-16 的 197 个 200 快照为同一内容 digest `6XEUOT3ZK2EAWMWX6X2XRHBAIDW24VB5`，不是 197 个公告。用窗口边界索引验证未滚动，不扩扫其他天或 Catchup。
- 计划切片覆盖 cs.CL/LG/DC/AI 与 cs.CV/RO、cs.AR/PL、cs.OS/PF、cs.IR/MA；无例行批次因而不从提交 API 重建这些分类的当窗公开集合。

## 每日源查询与停止位置

官方目录优先。受限目录辅以机构域过滤，使用 `"February 15, 2025"` / `"2025-02-15"` 与 `after:2025-02-14 before:2025-02-17` + 主题（model / agent / inference / multimodal / release 或相应中英文词），以第一屏相关官方结果或返回明确邻接日期为停止。索引无匹配不作零命中证明。官方 GitHub Search Repositories 的定点辅助语句是 `org:<官方组织> created:2025-02-14..2025-02-16`（ERNIE 用 `repo:PaddlePaddle/ERNIE`），只回答新仓库，不覆盖 release 或源码修改。

| 来源 | 实际取源与停止位置 | 排除与限制 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) 与 [News RSS](https://openai.com/news/rss.xml) 限 02-14～18 日字段。最近原文 [Guardian 内容合作 02-14](https://openai.com/index/openai-and-guardian-media-group-launch-content-partnership/)、[SWE-Lancer 02-18](https://openai.com/index/swe-lancer/)。 | 02-14 是内容合作，不是训练/系统新机制；SWE-Lancer 有项目内评价主题但日期窗外。论坛用户的 02-15 帖子不是原作者发布。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 按页面内 publishedOn，邻接 [02-14 MoU](https://www.anthropic.com/news/mou-uk-government) 与 [02-24 Claude 3.7](https://www.anthropic.com/news/claude-3-7-sonnet)。[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers) 官方同页更新记 02-13。 | 英国政府 MoU 是合作意向而非系统机制，技术更新均窗外；不展开安全测试的操作细节。 |
| SRC-GOOGLE-AI | [DeepMind News 第 8 页](https://deepmind.google/blog/page/8/) 的 February 2025 三条回原文：[Frontier Safety Framework 02-04](https://deepmind.google/blog/updating-the-frontier-safety-framework/)、[Gemini 2.0 02-05](https://blog.google/technology/google-deepmind/gemini-model-updates-february-2025)、[Flash/Flash-Lite 02-25](https://developers.googleblog.com/en/start-building-with-the-gemini-2-0-flash-family/)。[Google Research Publications](https://research.google/pubs/) 查看日级字段及 Year 过滤，[Research Blog RSS](https://research.google/blog/rss/) 当前底部 2026-01-12，无法倒补。 | 三条已具原始日期且均窗外；Google Research 目录未取得目标日首公开分母。日期域补检只取可隔离材料，未打开暂停对象。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 当前入口；[FAIR Blog 第 6 页](https://ai.meta.com/blog/?page=6) 的日期在 02-12 与 02-19 直接相邻。经 CDX 定点恢复 [2025-02-15 Research 入口](https://web.archive.org/web/20250215183502id_/https://ai.meta.com/research/)。 | Blog 有日期边界；Research 回复体未提取到历史日期目录，不能确认独立制品清单。 |
| SRC-QWEN | [Blog p3](https://qwenlm.github.io/blog/page/3/) 最旧 [QwQ-Max-Preview](https://qwenlm.github.io/blog/qwq-max-preview/) 02-25，[p4](https://qwenlm.github.io/blog/page/4/) 最新 [Qwen2.5-Max](https://qwenlm.github.io/blog/qwen2.5-max/) 01-28；各五条，查到第 4 页即停。 | 两项技术发布窗外，未用旧文章推导 02-15 的候选。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)、[模型版本目录](https://deepseek.com/en/transparency/)（直取 429，浏览索引返回官方文本），[API Changelog](https://api-docs.deepseek.com/updates/) 01-20 R1→03-24 V3 update；官方 GitHub 日期检索新仓库计数 0。 | KTransformers 的 V3 权重应用不改 DeepSeek 模型版本；未将限流当作覆盖证明，交叉用已可读官方版本表。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 列表底部 02-17，下一可见事件 02-19；[MoonshotAI](https://github.com/MoonshotAI) 及关联模型制品日期补检，GitHub 搜索限额。历史精确入口 CDX 02–03 月空。 | 不能从博客首条推断更早没有技术发布；已知 Kimi-VL 的仓库 04-09 创建，非本日。 |
| SRC-TENCENT-HUNYUAN | 用户暂停。 | 没有访问或替代取源。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查，见现行文章内嵌素材；[官方发行说明](https://docs.z.ai/release-notes/new-released) 的早期可见项仍远晚于窗口；zai-org/THUDM 日期仓库查询均空，历史 Research/News 精确 CDX 无对应目录。 | THUDM/Z.ai 搜索只能补候选线索，不能占当日官方文章目录。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers)；从官方页面 public bundle 确认 API 与页参数。调用 `GET https://seed.bytedance.com/api/get_article_list_v2?article_type=<1或2>&publish_year=2025&count=20&page_token=<0/20/40/60/80>&order_desc=true`，`x-tt-locale: US`。论文（type 1）读日期到 80，返回 13 条、`has_more:false`，邻接 02-17 catalog ID 202、02-13 ID 273；博客（type 2）token 20 有 02-25 ID 1763524053256 和 02-12 ID 1763522793930，token 40 `has_more:false`；时间字段按 Asia/Shanghai 取日期。ByteDance-Seed 新仓库日期查询为空。 | 只核官方目录日期身份。对不落窗的纸面正文不打开，未把宽列表变成逐篇审阅。 |
| SRC-BAIDU-ERNIE | [官方 Blog](https://ernie.baidu.com/blog/zh/) 实际返回最老 2026-04-15，[PaddlePaddle/ERNIE Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100) 仅 2025-06-30 的 ernie-4.5 发布；[官方 Q1 通告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results) 辅证 ERNIE 4.5/X1 在 3 月发布。精确历史 Blog CDX 空。 | GitHub 仓库本身 2019 已创建，不能用项目“当时不存在”关闭这行；未恢复当日文档索引。 |
| SRC-XIAOMI-MIMO | [官方 MiMo 页](https://mimo.xiaomi.com/) 与 [首代仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo)：`created_at: 2025-04-26T09:31:17Z`；[官方首代 README](https://github.com/XiaomiMiMo/MiMo) 的首代材料晚于窗口，组织日期查询无早期制品。 | 以首代研究线不适用处理，不以小米公司成立日期类推。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[MiniMax-01 官方 01-15 发布](https://www.minimax.io/news/minimax-01-series-2)、[项目 Release 索引](https://api.github.com/repos/MiniMax-AI/MiniMax-01/releases?per_page=100) 为空。目标月精确博客 CDX 空，官方组织日期仓库查询无新建。 | 01-15 的 Lightning Attention 不是当窗技术；空 GitHub 发行列表不代表历史研究站点没发表。 |

DeepEP/DeepGEMM：只沿 DeepSeek 日期发现线索打开[官方 DeepEP](https://github.com/deepseek-ai/DeepEP)和[官方 DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)入口；GitHub 日期元数据试取限额，两者没有当窗新发行信号，未开启全 patch 审阅。其他按需来源未触发。没有扫描每周来源。

## 当窗独立制品与证据

KTransformers 独立日期检索的具体句子包括 `KTransformers February 15 2025 release DeepSeek site:github.com/kvcache-ai/ktransformers OR site:kvcache.ai`。三份同族一手记录区分新 release、上传、既有源码变更：

- [GitHub v0.2.1 发布](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.2.1) HTML `relative-time: 2025-02-15T08:35:07Z`、提交 `65d73ea3f862bd33712db2c5ce81e745c24265b1`；[v0.2.0](https://github.com/kvcache-ai/ktransformers/releases/tag/v0.2.0) 为 02-10；[PR #294](https://github.com/kvcache-ai/ktransformers/pull/294) 02-14 已合并。使用正式发行日，不主张首次公开机制。
- [PyPI 精确 JSON](https://pypi.org/pypi/ktransformers/0.2.1/json)、[sdist](https://files.pythonhosted.org/packages/5f/33/e3e7ee629db896da7d865ba5afc5be6c40a647830dd1128353072818ee55/ktransformers-0.2.1.tar.gz)：仅 `ktransformers-0.2.1.tar.gz`，上传 `2025-02-15T08:20:26.144101Z`，下载核对 SHA-256 `164738512d6ac949a36481edb5334df3e4701d108b5b6f7a3a36c0938fc120fb`。这两项日期在北京时间同日；并列互证，不按小时筛候选。
- [精确差异](https://github.com/kvcache-ai/ktransformers/compare/v0.2.0...v0.2.1.diff)，核 `models/custom_cache.py` 初始化与 update、`operators/attention.py` Windows/Linux 路由、`operators/triton_attention.py` 祖先注释与两段归约、[tagged benchmark/changelog](https://raw.githubusercontent.com/kvcache-ai/ktransformers/v0.2.1/doc/en/DeepseekR1_V3_tutorial.md)。只读取源码包中直接相关文件，未安装或执行；包中的代码形状、映射与调用能支持“部署制品改变缓存消费者契约”，不支持 bitwise 等价、通用动态分页或端到端加速。Book anchor 为 Ch47，局部版本细节不另起章节。
