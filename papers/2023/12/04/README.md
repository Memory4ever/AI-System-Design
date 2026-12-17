# Daily Research — 2023-12-04

**规范：** V3
**窗口：** 2023-12-03 ～ 2023-12-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:26:18+08:00

## 1. 结论

本窗 arXiv CS 日榜仍为 12-01，窗后恢复正常新榜；登记切片与同期时刻表均不支持 12-03 有常规 CS 新公告。发现并独立审阅 1 项 Qwen-72B-Chat 当日代码制品的局部正确性修订，只作为报告证据，不改 Books。它与旧模型初发分开，未运行代码或验证后端。历史机构页缺失列为保留范围，不声称全部来源零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,450 条按 BJT 切割；[API 12 月更新账](https://developers.openai.com/api/docs/changelog#december-2023)无 12-03 项。 | 已检查 | 仅覆盖公开 RSS 和更新账；社区答复不算研究。 |
| SRC-ANTHROPIC | News 近窗 exact CDX 空；Research 本日重放 HTTP 403；Claude 2.1 与 API 改善官文日期分别为 11-21 和 12-19。 | 受阻 | 缺本窗 Research 实档，不将近邻原文当全量目录。 |
| SRC-GOOGLE-AI | [Google Research 12 月档](https://research.google/blog/2023/12/)无 12-03 卡；Publications 备用回放实取 HTML 和精确目录 JSON；DeepMind 当期出版索引实见夹窗 12-02、12-04。 | 受阻 | 目录按年无逐日公开字段，需同窗作者正文或可核日期的目录记录；已恢复部分不重抓。 |
| SRC-META-AI | [近窗 Research 根](https://web.archive.org/web/20231204005120id_/https://ai.meta.com/research/)实读精选卡、官方博客的 11-30／12-04 具名条。 | 受阻 | 根页面并非逐日论文表，缺同期列表分页。 |
| SRC-QWEN | Qwen / Qwen-Audio 默认分支查询均空；[作者分发履历](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main)的 12-03 确版修订见 §4。 | 已检查 | 仅限实际仓与已定位制品，不推所有衍生权重均通过回归。 |
| SRC-DEEPSEEK | [本窗站点](https://web.archive.org/web/20231203055325id_/https://www.deepseek.com/)实取产品壳；DeepSeek-LLM 默认分支本窗筛选无条。 | 受阻 | 缺日级 Research 或同窗独立技术公告。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)现行端点与早期产品根 exact CDX。 | 受阻 | 缺带本窗日期的早期技术正文。 |
| SRC-TENCENT-HUNYUAN | 继续遵守用户暂停，未访问。 | 受阻 | 需明确恢复授权；不换入口。 |
| SRC-ZAI | Research 当前入口，旧入口 exact CDX 与 ChatGLM3 仓时段过滤。 | 受阻 | 缺当期研究目录；空提交列表只证对应分支。 |
| SRC-BYTEDANCE-SEED | 当前官方论文目录、历史路径 exact CDX（超时）；[官方 2023 年论文筛选](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)返回计数 12、无论文实体。 | 受阻 | 需本窗可见标题和发布日期的原始目录或具名作者论文，不能把缺列表记零。 |
| SRC-BAIDU-ERNIE | [千帆更新史 2023 年 12 月表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)无当日记录，ERNIE 技术博客 CDX 与官仓分支切片无对象。 | 受阻 | 产品更新史不替代 ERNIE 研究目录。 |
| SRC-XIAOMI-MIMO | 官方项目晚于本窗（2025-04 首代 MiMo）。 | 不适用 | 仅限此来源 ID。 |
| SRC-MINIMAX | 当前双语 Blog，其中旧中文路径近窗 exact CDX 空。 | 受阻 | 缺早期技术正文或作者同窗制品履历。 |
| SRC-ARXIV | [05:06 与 15:03／15:17Z 原件](../_sources/daily-20231204/DISCOVERY.md#arxiv直接档案与相邻阳性对照)仍为 12-01 的 696 行旧榜；官方本期日历、12-04 实际新榜和 DataCite 对照互证。 | 已检查 | 限常规 CS 批次及 DOI 登记字段；不宣称其它分发渠道无公开。 |

按需组未见其它具名触发。复查入口、抓取范围与实际停点见[发现记录](../_sources/daily-20231204/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen-72B-Chat 12-03 工件修订](https://huggingface.co/Qwen/Qwen-72B-Chat/resolve/a8860bb21ed0d7fee0ee86a59553c983a3b29cbf/modeling_qwen.py) | 2023-12-03 | 修订 SDPA fallback 的遮罩写回语义；3 + 1 + 1 = 5 | 深入完成 | 仅报告：精确版本错误，不在书稿推广该原地写法 |

## 4. 证据与知识整合

### [Qwen-72B-Chat 12-03 工件修订](https://huggingface.co/Qwen/Qwen-72B-Chat/resolve/a8860bb21ed0d7fee0ee86a59553c983a3b29cbf/modeling_qwen.py)

对比[发布前确版](https://huggingface.co/Qwen/Qwen-72B-Chat/resolve/2cd9f76279337941ec1a4abeec6f8eb3c38d0f55/modeling_qwen.py)。有传入遮罩、走 PyTorch 2 SDPA fallback 而非量化 cache 的分支，原代码调用了非原地遮罩填充而没有使用返回的张量；新版本改单行，尝试在传给 SDPA 的同一张量上合入因果遮罩。静态差分只证写回尝试：`expand` 产生的广播视图可能 alias；非方阵分支把 `causal_mask` 设为 `None` 时仍存在这行之前的 `.size(2)` 读取。该变更不认证广播视图、非方阵、其他后端或性能。Owner `MODEL-SELF-ATTENTION` 的 [Ch14 遮罩段](../../../../books/part-02-model/14-self-attention.md#mask-定义哪些边可以存在)已明确 padding 不能替代因果约束；不把单版修订当作通用实现建议。

## 5. 缺口与下一步

本窗无可继续执行的未结项。以下为外部终态保留项，不支持正面证据、Books 或无遗漏断言；仅在取得对应原件后定点重开：

- Anthropic、Google、Meta：分别需 12-03 的 Research 实档、含日级公开字段的 Publications 条目、同期 Meta Research 列表/文章。分别从 §2 及[发现记录](../_sources/daily-20231204/DISCOVERY.md#日频机构查询和停止位置)重开，不重扫已知博客或年度同哈希目录。
- DeepSeek、Kimi、智谱、Seed、ERNIE、MiniMax：需各自 12-03 同窗、可核技术正文或作者制品发布；前述入口没有日级实证，Seed 年列表还缺实际标题和日期。千帆更新账仅限产品切片，不能代 ERNIE 研究。混元只有用户明确授权恢复才可重开。
- Qwen 证据在两确版差分处闭合。本次不宣称运行正确；只在出现原版本对应回归记录或新的具体纠错时重开受影响的实现命题。

## 6. 复核

复核者：本月 12-06～12-10 日期隔离作者，非本日报作者。
结论：通过

重新提取并比对唯一拟入选家族的两份确版文件及分发 API；确认是当窗单行写回变更，补明 `expand` 别名与 `None` 前置读的静态界限；未执行模型。核过 Ch14 实际论点，保持仅报告，无书稿写入。独立重放两份 12-03 CS 榜和下一批，并复算 DataCite 0/786 阳性对照；未逐篇筛窗外旧榜。机构抽核 Google（含恢复精确数据文件）、Seed、百度历史切片，其余沿用作者所列入口与保留边界，未冒称逐站重查。[独立证据与剩余边界](../_sources/daily-20231204/REVIEW.md)。
