# Daily Research — 2024-07-06

**规范：** V3
**窗口：** 2024-07-05 ～ 2024-07-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:11:10+08:00

## 1. 结论

可核原始来源没有发现达到准入的材料。北京时间 7 月 5 日的 arXiv 常规公告因美东 7 月 4 日假期跳过；仍显示 7 月 4 日批次的回放不是新榜。独立复核补获本窗 CodeGeeX4-ALL-9B 公开工件：是有证据的版本发布，但首发快照没有披露可归因的新机制或足以比较设计的实验。千帆的 KTO 训练与数据导入变更、MiniMax 展台预告在窗前。候选 0，Books 改动 0；未恢复的档案不作为无遗漏依据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)：实际可见相邻条目 06-27 CriticGPT `10:00Z`、07-10 合作公告 `06:30Z`，两侧记录确定后停止。 | 已检查 | 仅可见 Research/订阅面。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及[官方 News](https://www.anthropic.com/news?subjects=alignment)核当窗模型、Agent、训练和评估；[独立评测资助公告](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations)原文标 07-01，窗外且没有评测结果。 | 受阻 | 可见条目及日期限定查询不足以证明 07-05 研究目录已恢复。 |
| SRC-GOOGLE-AI | [DeepMind News p9](https://deepmind.google/blog/page/9/)的年中发布段、[Google Research 2024-07 Blog](https://research.google/blog/2024/07/)页末 7 个条目，最早为 07-09；[Publications](https://research.google/pubs/?category=2024)仅作基础模型、推理和系统主题的本窗线索。 | 受阻 | Blog 月切片有边界；论文年档不提供当日首公开全集。 |
| SRC-META-AI | [FAIR Blog p9](https://ai.meta.com/blog/?page=9)可见 06-20 至 07-23 段；[官方混合目录 p15](https://ai.meta.com/global_search/?page=15)核 07-02 3DGen 家族到 07-08 优化论文，[3DGen 技术条目](https://ai.meta.com/research/publications/meta-3d-gen)日期 07-02。 | 受阻 | 混合检索与新闻不代表完整历史发表段。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)的 `+0800` 日期段：06-07 Qwen2 → 08-08 Qwen2-Math，相邻项无当窗。 | 已检查 | 限该公开订阅面。 |
| SRC-DEEPSEEK | [版本公告](https://api-docs.deepseek.com/updates/) 06-28 V2-0628→07-24 Coder-V2-0724；[V2](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-07-04&until=2024-07-06)、[Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commits/main/?since=2024-07-04&until=2024-07-06)主支定点均返回空。 | 已检查 | 不扩到未公布内部开发或所有分支。 |
| SRC-MOONSHOT | [Platform Changelog](https://platform.kimi.com/blog/posts/changelog) 07-01 缓存公测→07-10 扩大可用层级；[Mooncake 主支](https://github.com/kvcache-ai/Mooncake/commits/main/?since=2024-07-04&until=2024-07-06)在上述日期查询无提交。 | 已检查 | 两侧产品记录不移动机制首公开，主支仅支持所查发布线索。 |
| SRC-TENCENT-HUNYUAN | 整源和不可分资料按用户授权暂停，未查任何路径。 | 受阻 | 仅获明确恢复授权后定点再查。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，补[GLM-4 项目](https://github.com/zai-org/GLM-4/commits/main/?since=2024-07-04&until=2024-07-06)所见 7 个 07-04 提交，并按[官方活动回顾](https://www.zhipuai.cn/en/news/108)与[作者开源工件](https://huggingface.co/zai-org/codegeex4-all-9b/tree/642be224eb8b99e8198f730a6667839bf55b87f3)定点核 07-05 CodeGeeX4 首发。 | 受阻 | 已核具名同窗发布及排除理由，但未恢复其余 07-05 历史技术目录。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[年度论文入口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)、[技术 Blog](https://seed.bytedance.com/en/research)；英文论文 0→20→40 为 19/18/10，中文同页标 0/0/0。Blog 英文 0→20 为 2/0，中文 0→20→40 为 2/0/0，均到结束。已返回条目不见当窗。 | 受阻 | 论文总量字段 52、Blog 英文 31/中文 43，实际返回不等于该字段；不视为历史全覆盖。 |
| SRC-BAIDU-ERNIE | [技术入口](https://ernie.baidu.com/blog/zh/)、[ERNIE 工件](https://github.com/PaddlePaddle/ERNIE)、[千帆日志 2024 年 7 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)和[百度智能云活动回顾](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)：日志 07-04 后邻 07-08；另有 07-05 会上企业开放、训练及平台更新，区分事件与报道日期。 | 已检查 | 核到服务事实，无新机制证据；限上述入口和具名事件。 |
| SRC-XIAOMI-MIMO | [官方披露 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)与 [MiMo 仓库](https://github.com/XiaomiMiMo/MiMo)定位首个开源 MiMo 推理模型为 2025 年 4 月。 | 不适用 | 不泛化到小米其他研究。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)的本窗主题与[中文官方 News 最早分页](https://www.minimax.cn/api/news?page=9&locale=zh)；其 07-03 WAIC 预告标 07-04 现场行程，非研发结果。 | 受阻 | 现存技术列表未恢复到 07-05，不以官网最终库页当当时全档。 |
| SRC-ARXIV | [当年官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)列美东 07-04 为休假；[07-05 原站回放](https://web.archive.org/web/20240705132850id_/https://arxiv.org/list/cs/new)北京时间深夜抓取仍标 07-04（406/41/269），[下一实际 07-08 原榜](https://web.archive.org/web/20240708042014id_/https://arxiv.org/list/cs/new)标 07-08（630/93/415）。 | 已检查 | 当窗无常规 New/Cross/Replacement；不据此排除作者独立发布。 |
| 表外：[OpenBMB](https://github.com/OpenBMB/MiniCPM#news) | 定点核 07-05 MiniCPM-S-1B 公告、[作者工件历史](https://huggingface.co/api/models/openbmb/MiniCPM-S-1B-sft/commits/main)和较早 ProSparse。 | 已检查 | 只核已知工件，不扩扫机构或把工件公告当新论文。 |
| 补检：[DataCite](https://api.datacite.org/dois) | `client-id=arxiv.content` 的 [本窗登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-04T16%3A00%3A00Z+TO+2024-07-05T15%3A59%3A59Z%5D&page%5Bsize%5D=1) 0；同口径 UTC 00–16 时段 07-04 为 831、07-08 为 1378。 | 已检查 | 只是活端点的 v1 登记旁证，不覆盖修订或其他渠道。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

按当年日程，美东 7 月 4 日 20:00 本应对应北京时间 7 月 5 日 08:00，假期推迟至下一实际批次。回放中的 7 月 4 日页眉对应美东前一晚的批次；7 月 5 日没有在该 CS 主题入口出现新批次。邻榜只核页眉和状态，不重跑其他日题摘。DataCite 零登记是旁证，不替代公告规则，也不代表所有原件无发布。

[Meta 3DGen](https://ai.meta.com/research/publications/meta-3d-gen)为 7 月 2 日原记录，[Kimi 公测](https://platform.kimi.com/blog/posts/context-caching)为 7 月 1 日版本事件；千帆 7 月 4 日 KTO 数据/平台接口不迁至本窗。已观察到的官方回放、日期索引或访问缺口不构成本窗新机制。无可评分家族，不改 Books。

CodeGeeX4-ALL-9B 的发布发生于 7 月 5 日论坛，7 月 10 日是智谱回顾文章日期；[作者仓库元数据](https://huggingface.co/api/models/zai-org/codegeex4-all-9b)的创建时间为 `2024-07-05T02:09:57Z`，锁定首发日工件与公告同事件。此处用的是作者原始卡与工件，不拿平台索引当首公开。首发卡说明从 GLM-4-9B 继续训练并组合编程任务，工件证实权重和配置存在；[CodeGeeX2 原仓](https://github.com/zai-org/CodeGeeX2)已有补全/infilling。首发未提供可归因的训练变化或多角色联合与分离部署的控制对照，较新卡的榜单不能回填为发布时证据。因此在来源阶段关闭为发布事实，不进入候选，不据此改书。

同日的两条定点复查不增加候选。百度智能云 07-08 站文追述 07-05 会上向企业开放 ERNIE 4.0 Turbo，增加已知 DPO/KTO 的训练支持，并宣布量化选项和搜索结合 RAG；未披露对应算法、隔离对照或性能条件，且 KTO 的平台接口已于 07-04 见日志。OpenBMB 的 MiniCPM-S-1B 公告归 07-05，但 [ProSparse v3](https://arxiv.org/html/2402.13516v3)已给出 MiniCPM 稀疏训练与有限对照，[v4](https://arxiv.org/html/2402.13516v4)在前一日只是补同工件链接。作者仓有 06-03 复制历史及 07-04 `16:02Z`（北京 07-05）的 README 更新；提交日不是公网上线时刻。公开版本与已知机制分开，不给新分，不采用稀疏比例作为系统延迟保证。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。
- Anthropic Research、Google Research 论文、Meta 研究档、智谱、Seed、MiniMax：各缺目标自然日明确可读的原机构日期切片，缺口见 §2。获得带公开日期的日期档案或可定日同窗原文后仅重开相应源。不能用当下目录未命中或旧项目更新时间补证。
- 腾讯混元及不可分材料、指定 OpenReview `FDruZlKWUb` 保持暂停；不查镜像，不计零。AI for Science 按 ROADMAP 暂缓。

## 6. 复核

复核者：jul04（非本日报作者）

结论：通过

非作者复现了 07-05 回放仍标 07-04、07-08 原榜和本窗 DataCite 登记 0，复核 OpenAI、Qwen 日界与 Z.ai 原始工件。发现原稿漏记 07-05 CodeGeeX4，已补官方事件与精确首发卡，并以早版已有功能、未披露新机制及不可归因结果完成排除；不因排除而把事件当不存在。候选 0，无 Books 写入。全源行、缺口、V3 与变更范围已核对；未声称未恢复档案完整。
