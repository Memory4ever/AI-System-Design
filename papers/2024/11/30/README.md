# Daily Research — 2024-11-30

**规范：** V3
**窗口：** 2024-11-29 ～ 2024-11-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:47:19+08:00

## 1. 结论

本窗未发现满足准入的技术增量。核到两项相关窗内事件：智谱在 OpenDay 发布升级的 AutoGLM 与 GLM-PC 内测，官方资料能确认产品能力和可用性，但没有给出新的 GUI 执行机制及其验证；百度千帆公开了批量推理支持模型的发现接口，没有改变任务执行语义。两项已筛选，均不进入候选，证据审阅 0 项，Books 无需改动。

arXiv 当窗的例行公告遇到美国感恩节顺延。看似落在 11-29 的 CS 页面快照，页眉仍是 11-28 的旧批次，不将其论文或替换事件迁进来。机构目录的历史覆盖限制见 §5；无候选不是对整个窗口的零发布断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 及 [News RSS](https://openai.com/news/rss.xml) 日期字段切片；两侧最近条目为北京时间 11-21、12-04，窗口无 feed 项 | 已检查 | feed 日期不代表站外先发 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 定点补检及 [11-29 UTC News 原档](https://web.archive.org/web/20241129235416id_/https://www.anthropic.com/news)、[12-01 UTC 原档](https://web.archive.org/web/20241201010440id_/https://www.anthropic.com/news)；两份新闻目录顶部均为 11-26 Styles、11-25 MCP，无本窗新增卡片 | 已检查 | 原档直接覆盖 News 列表，直达 Research 的独立文章只按目标日主题补检 |
| SRC-GOOGLE-AI | [DeepMind 论文目录第 3 页](https://deepmind.google/research/publications/page/3/) 12-04→11-26；[Google Research 2024 博客](https://research.google/blog/2024/) 12-04→11-25；另在 [Publications](https://research.google/pubs/) 补查训练、推理、多模态与 Agent 的目标日线索 | 已检查 | 目录为所选记录；主题补检不是 Google 全部出版物的历史快照 |
| SRC-META-AI | [官方检索第 11 页](https://ai.meta.com/global_search/?page=11) 的 12-10→11-20 与 [第 12 页](https://ai.meta.com/global_search/?page=12) 相接；补得[窗口后的 12-02 官方 Blog 快照](https://web.archive.org/web/20241202065153id_/https://ai.meta.com/blog/)原页最晚条目为 11-22，11-28～30 的模型/FAIR 定点没有具名本窗技术原件 | 已检查 | 只支持所查官方目录和主题切片，不是历史 Research 全站正文归档 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 日期切片；[QwQ-32B-Preview](https://qwenlm.github.io/blog/qwq-32b-preview/) 为 11-28 00:00:03+08，窗外；本窗无条目 | 已检查 | 无 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/) 与官方 API News 的 [11-20 R1-Lite](https://api-docs.deepseek.com/news/news1120/)、[12-10 V2.5-1210](https://api-docs.deepseek.com/news/news1210/) 相邻条目；补查官方域与 [deepseek-ai](https://github.com/deepseek-ai) 模型及推理主题，未得窗内原件 | 已检查 | API News 非全部研究活动或旧仓变更 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 的[历史变更](https://platform.kimi.com/blog/posts/changelog) 夹在 12-02 与 11-04；[MoonshotAI](https://github.com/MoonshotAI) 近邻日期新建仓查询为 0，官方模型主题补查未得当日材料 | 已检查 | 仓库创建结果不覆盖旧仓变更，平台变更仅代表可见目录 |
| SRC-TENCENT-HUNYUAN | 按用户边界暂停整源及其不可分材料，未发起请求 | 受阻 | 用户暂停，不记为零命中；见 §5 |
| SRC-ZAI | 首查 [Research](https://www.zhipuai.cn/zh/research)，定点核[活动文](https://www.zhipuai.cn/zh/news/68)、[厂商回述](https://www.zhipuai.cn/zh/news/76)和 [AutoGLM v1](https://arxiv.org/abs/2411.00820v1)；确认 GLM-OS/OpenDay 产品发布是本窗事件，技术候选未新增 | 受阻 | 已核到活动，独立发表的历史论文目录未完整复原；活动日与 CMS 字段分开，不据此推定后台实现 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)和[博客](https://seed.bytedance.com/en/research) 2024 目录 API 英文切片；论文首批跨 12-03→11-26，博客两条跨 12-12→10-11 且续页无结果 | 已检查 | 目录接口的总数不等于英文可见记录数；不据此宣称覆盖所有语言的历史发布 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 官方仓](https://github.com/PaddlePaddle/ERNIE)限域补检，并核[千帆更新记录 2024 年 11 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 11-29 行；仅新增查询支持批推理模型的接口 | 已检查 | 查询能力不证明执行机制改变 |
| SRC-XIAOMI-MIMO | [小米披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 将公开推出 MiMo 定在 2025 年 4 月 | 不适用 | 指定研究源尚不适用，不外推小米当时没有其他 AI 系统工作 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)及 [Agent 技术目录](https://agent.minimax.io/docs/techblog)，[MiniMax-AI](https://github.com/MiniMax-AI) 近邻日期仓库查询；定点核 Video-01 官方发布，未得 11-29 具名研究材料 | 受阻 | 当前博客和仓库不能重建 2024-11-29 的历史研究目录 |
| SRC-ARXIV | [2024 当期公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)将美东 11-28 列入顺延假日；[CS 快照](https://web.archive.org/web/20241129010043id_/https://arxiv.org/list/cs/new)页眉仍为 11-28，DataCite 登记量只作旁证 | 已检查 | 本窗各约定分类无例行公告批；不据此排除站外公开或非例行事件 |

未扫描每周组。除具名日期及证据核对外，没有触发按需来源的发现扫描；执行与停止点见 [原始来源与筛选](../_sources/daily-20241130/SOURCES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无候选进入证据审阅。两条容易误收的线索分别是 Agent 产品可用性与批任务模型发现 API；[原始筛选记录](../_sources/daily-20241130/SOURCES.md#具名线索与处置)区分了实际事件、旧稿与后续披露。没有把内测演示写成可靠性评价，也没有把查询接口当作新的调度或执行机制。Books 判断纳入本次，无新论点需写入。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [智谱 Research](https://www.zhipuai.cn/zh/research)：本窗已能定到活动，未复原同期独立论文目录；不能用产品说明代替论文或精确版本。取得同期目录或明确落窗的作者稿、版本化技术说明后，只重开对应智谱材料。
- [MiniMax](https://www.minimax.io/blog)：缺 11-29 的可复查历史研究列表；现行目录、仓库创建结果及窗外 Video-01 发布原件不能代替。取得同期列表或明确落窗的作者发布后，只重开对应 MiniMax/海螺材料，不作零发布断言。
- 腾讯混元整源及其不可分材料、用户点名暂停的 OpenReview 项：不取原件或替代入口，不记入正面证据、Books 或完整覆盖；只在用户解除对应暂停后定点重开。AI for Science 继续按 ROADMAP 暂缓。

## 6. 复核

复核者：主智能体（独立于当日报告作者）

结论：通过

核对美东感恩节延期公告、本窗 UTC 边界、旧 CS 页标题以及有阳性对照的 DOI 查询；抽检固定来源的公告、官方快照和搜索停止点。智谱活动和 CMS 标注是不同日期、历史论文/新公开权重不能倒填；百度只新增查询。补证 Meta 的 12-02 归档所见最新日期，不再保留可恢复的 Blog 缺口。无准入项、不更新 Books；暂停和外部归档缺口隔离。V3、相对链接和空白检查通过。
