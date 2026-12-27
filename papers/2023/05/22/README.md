# Daily Research — 2023-05-22

**规范：** V3
**窗口：** 2023-05-21 ～ 2023-05-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:21:05+08:00

## 1. 结论

北京时间 05-21 的两份 arXiv 回放还在 05-19 榜，未发现该日的常规公告；Google Research 当窗博客没有条目。Meta 的多语语音新闻虽在近窗查询命中，其原始 UTC 时间明确不在本窗。已核来源当前候选与证据审阅均为 0，没有可进入 Books 的增量；部分机构日级目录不可得，未据此推定没有当窗发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)五月记录，05-18 iOS 与 05-22 Superintelligence governance 之间无 05-21 条目 | 已检查 | 限 feed 切片，不代表所有站内技术发稿 |
| SRC-ANTHROPIC | [05-27 Research 回放](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)的研究题录，解释性条目日期 05-24 和 05-04 跨过 05-21 | 已检查 | 限同期 Research 所列记录 |
| SRC-GOOGLE-AI | [05-21 北京日窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-20T16%3A00%3A00Z&published-max=2023-05-21T16%3A00%3A00Z&max-results=50) 日界内无条目；[其他官方索引](../_sources/daily-20230522/DISCOVERY.md#官方目录和窗外条目)只作有界补检 | 受阻 | 博客切片已收束；出版索引没有日粒度，DeepMind 日级研究目录缺失 |
| SRC-META-AI | [Newsroom 日期查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-20T00:00:00&before=2023-05-22T23:59:59&per_page=100&_fields=link,date,date_gmt,title)三条均在 05-22 UTC；相关多语语音新闻原 `date_gmt=2023-05-22T16:15:45` | 受阻 | Newsroom 非 FAIR 历史研究目录，不能作后者的零命中结论 |
| SRC-QWEN | [官方网 04-11 亮相](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)、[Qwen 公开仓](https://github.com/QwenLM/Qwen)现有资料界定已知事件 | 受阻 | 缺 05-21 当期通义技术目录及有日期的官方正文 |
| SRC-DEEPSEEK | [DeepSeek-Coder 官方仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)创建字段是 10-20，非组织公告历史 | 受阻 | 缺 05-21 公开技术索引，不能以现仓日期作回溯覆盖 |
| SRC-MOONSHOT | [组织官方历程](https://www.moonshot.cn/)给出 2023 年春成立、10 月产品亮相，均非本窗具日技术原件 | 受阻 | 缺同期发布索引及可核日作者技术原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问机构及替代渠道 | 受阻 | 仅待显式解除暂停 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)现行页不是 2023 日历；[ChatGLM-6B 窗内提交](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-05-20T16:00:00Z&until=2023-05-21T15:59:59Z&per_page=100)空数组 | 受阻 | 单仓默认分支不替代公开研究目录 |
| SRC-BYTEDANCE-SEED | [当前论文目录](https://seed.bytedance.com/en/public_papers)与[团队官方背景](https://seed.bytedance.com/en/blog/peking-university-bytedance-doubao-large-model-system-software-joint-laboratory-established-focusing-on-key-issues-in-ai-system-software)不提供本日可检历史 | 受阻 | 缺本窗作者技术目录或公开原件 |
| SRC-BAIDU-ERNIE | [官方 ERNIE 仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-20T16:00:00Z&until=2023-05-21T15:59:59Z&per_page=100)窗内提交空数组；五月内测不是按日公开技术发稿 | 受阻 | 缺本窗公开原件或独立日级目录 |
| SRC-XIAOMI-MIMO | [MiMo 技术页](https://mimo.xiaomi.com/)现有模型线的公开技术活动始于 2025 年 | 不适用 | 仅限 MiMo 模型线 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog)不能回溯到 05-21；[作者披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)为月份级里程碑 | 受阻 | 缺目标日对应的确版技术材料及可核发布日期 |
| SRC-ARXIV | [05-21 两份官方 New/Cross/Replace 回放、公告日程及注册旁证](../_sources/daily-20230522/DISCOVERY.md#arxiv-公告与主题边界) | 已检查 | 无本日常规批次，未将 05-19 旧榜重做选题 |

未发现实际触发按需来源的本窗原始发布，不扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

未确认具备落窗条件和贡献增量的候选。

## 4. 证据与知识整合

没有取得本窗可采用的新机制、比较证据或重要修订。对 [Meta MMS 新闻原件](https://about.fb.com/news/2023/05/ai-massively-multilingual-speech-technology/)仅作日期排除；新闻日期不决定同一论文家族的论文首公开日。本窗无 Books 差额或 PRE 请求。

## 5. 缺口与下一步

**本窗终态保留项：** 不支持正面证据、候选、Books 或无遗漏判断。Google/DeepMind Publications、FAIR、其他机构及历史模型线的日期目录见 §2 的具体范围。各以可裁 05-21 北京日窗的同期官方目录，或含可靠公开日期的确版技术原件定点重开；混元仅在用户解除暂停后处理。

## 6. 复核

复核者：主协调（非日报作者）
结论：通过

[独立复核原件](../_sources/daily-20230522/FINAL_INDEPENDENT.md)复取两份同期公告，重取 Meta 新闻窗外样本，核 Google Atom 零结果及覆盖边界，确认没有可采用候选或 Books 改动。V3 结构与一致性校验通过，不替代语义复核。
