# Daily Research — 2024-11-24

**规范：** V3
**窗口：** 2024-11-23 ～ 2024-11-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:10:20+08:00

## 1. 结论

本窗是北京时间 2024-11-23（周六）。arXiv 的当年公告日程与相邻公告页一致，本窗没有例行公告；当日也未见 arXiv 登记方的可发现 DOI 新登记。已恢复的机构入口未发现确认落窗且通过准入的材料家族，候选 0、审阅完成 0，未产生 Books 采用、已有覆盖判断或书稿改动。部分历史目录只恢复了片段，另有用户暂停范围；这不是对全部机构来源零发布或无遗漏的断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按 `pubDate` 换算北京时间，日期夹点为 11-21 红队研究更新及 12-04 Morgan Stanley 案例；窗内 0 条。 | 已检查 | 无（可见官方 RSS） |
| SRC-ANTHROPIC | [11-20 Research 存档](https://web.archive.org/web/20241120012651id_/https://www.anthropic.com/research)、[11-22 News 存档](https://web.archive.org/web/20241122192428id_/https://www.anthropic.com/news) 与当前官方具名页面；11-19 评测、11-22 AWS/Trainium、11-25 MCP 均窗外。 | 受阻 | 未恢复覆盖本窗的 Research 历史目录；新闻页快照与定点材料不替代目录。 |
| SRC-GOOGLE-AI | [Google Research 2024 Blog](https://research.google/blog/2024/) 日期夹点 11-21/11-25；[DeepMind News p8](https://deepmind.google/blog/page/8/) 的 11 月两条为 Science，往下到 10 月停止。Publications 官网及当时 [Google Research 目录快照](https://web.archive.org/web/20241122221327id_/https://research.google/pubs/) 只作范围核查。 | 受阻 | Blog 切片无纳入；两个 Publications 目录未恢复可按本窗及主题核对的分段，用户指定项未访问。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [同期快照](https://web.archive.org/web/20241126223225id_/https://ai.meta.com/research/)、[Blog p13](https://ai.meta.com/blog/?page=13) 日期夹点 11-13/12-06；出版目录未给可用目标段。[SPDL Blog](https://ai.meta.com/blog/spdl-faster-ai-model-training-with-thread-based-data-loading-reality-labs/) 标注 11-22，核心机制已有较早的公开项目记录，不搬窗。 | 受阻 | Blog 不是 Publications 的全量代理，缺 FAIR 主线历史条目清单。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 按 `pubDate` 换算，北京时间 11-15 Qwen2.5-Turbo / 11-28 QwQ 夹点，窗内 0 条。 | 已检查 | 无（可见官方 RSS） |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)、[API 更新日志](https://api-docs.deepseek.com/updates/)；日志 `2024-09-05` / `2024-12-10` 夹点，另核 [R1-Lite Preview](https://www.deepseek.com/en/news/r1-lite-preview/) 11-20 与 [V3](https://www.deepseek.com/en/news/deepseek-v3/) 12-26 的原始日期。 | 受阻 | API 日志窗内无发布；可见 Research 列表仅到 2025-05，未恢复 2024-11-23 研究公告目录。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 与 [官方发布记录](https://platform.kimi.com/blog/posts/changelog)；发布记录 11-04/12-02 相邻，Blog 列表可见 2024 条目至 9 月；[作者组织](https://github.com/MoonshotAI) 作定点核查。 | 受阻 | API 记录窗内无发布；未恢复同时覆盖本窗的模型研究/项目发布清单。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源及不可分项；未访问、未从其他入口替查。 | 受阻 | 授权暂停，不计零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 时间排序可见首段止于 2025-12-09；历史存档请求跳至 2026，补查 [GLM-4](https://github.com/zai-org/GLM-4)、[CogVideo](https://github.com/zai-org/CogVideo) 作者入口与[发布说明](https://docs.z.ai/release-notes/new-released)。 | 受阻 | 无可验证覆盖本窗的 Research 归档或发布清单，项目首页不代替历史目录。 |
| SRC-BYTEDANCE-SEED | [官方目录](https://seed.bytedance.com/en/public_papers) 后端按 `2024`、日期倒序、每游标 20 项；英文论文 p0 实返回 19 条，11-20/11-26（北京时间）夹点；英文技术 Blog 2 条、p20 明确末页。中文游标止于 p40，详见[记录](../_sources/daily-20241124/DISCOVERY.md#seed-论文与技术博客)。 | 已检查 | 无（官方目录可见日期切片）；不把后台跨语言总量当作当天数量，不纳入 AI for Science。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 作者仓库](https://github.com/PaddlePaddle/ERNIE) 与 [千帆官方 2024-11 日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)；11-22 模型管理 API、11-25 SDK 两行相邻，无 11-23 行。 | 受阻 | 官方日志可核窗口，但同期研究博客/论文目录未恢复；存档请求跳至 2025。 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo) 与[发布回顾](https://mimo.mi.com/docs/en-US/news/latest/v2.5-open-sourced) 指向 2025-04 首个开源 MiMo 推理模型。 | 不适用 | 本项目列定的 MiMo 公开研究发布在目标窗口后建立；不推及小米其他研究。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)技术博客、[Agent 技术博客](https://agent.minimax.io/docs/techblog) 与[作者组织](https://github.com/MiniMax-AI)；中文博客目标存档请求跳至 2026；[MiniMax-01 公告](https://www.minimax.io/news/minimax-01-series-2) 是 2025-01-15。 | 受阻 | 入口可查，不具备 2024-11-23 的原始发布序列；单篇窗外公告不作覆盖。 |
| SRC-ARXIV | [2024 官方日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) 与 `cs/new` 存档前后公告页眉 Fri 22、Mon 25，美东时间换算和 DataCite 当窗查询见[原始记录](../_sources/daily-20241124/DISCOVERY.md#arxiv-公告边界)。不扫描邻榜、不使用 Catchup。 | 已检查 | 本窗无例行公告；DataCite 仅为登记旁证，不替代修订/公告清单。 |

按需来源未触发：未发现落窗的会议、协议或版本事件，也无本窗候选需要定点补证；窗外 MCP 不触发本次来源。用户指定的单项暂停不作补查。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无落窗候选，不执行逐篇评分、审阅或 Books 整合。来源日期及排除理由见[发现记录](../_sources/daily-20241124/DISCOVERY.md)；窗外页面仅提供日期或目录边界，不作为本窗技术证据。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在所列原件、身份或授权实际变化时定点重开。
- 外部保留项：Anthropic Research、Google Publications、Meta FAIR Publications、DeepSeek Research、Moonshot 研究发布、Z.ai Research、ERNIE 技术发布、MiniMax Research 的可用当日原件不足，具体入口及已得范围见 §2。重开条件是相应官方本窗目录、可验证的同期存档或带公开日期的具名作者原件；分别只补对应入口或具名条目。不以较新的主页、GitHub 组织总览或相邻单篇推定零发布，不用于候选、Books 或无遗漏断言。
- 暂停范围：腾讯混元整源、与其不可分的项及用户指定的暂停项均未恢复；只有用户授权解除时定点重开，不从档案、镜像或其他入口绕过。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）。

结论：通过

核查北京周六的 arXiv 日程、前后两份官方页眉与 DataCite 零登记旁证；回读 Seed 英中实际返回行与停止位置、Meta SPDL 的冻结作者 README 与公共仓事件、官方发布时间粒度和出窗 MCP。核对全部固定源状态并抽查日期/范围排除：没有把日期标签换成精确时刻、把旧同核传播重计或把未恢复历史分片算零。可核范围没有应采用材料，不改 Books。V3 与空白检查另过。
