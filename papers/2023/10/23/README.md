# Daily Research — 2023-10-23

**规范：** V3
**窗口：** 2023-10-22 ～ 2023-10-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T20:07:42+08:00

## 1. 结论

在已取得的日源切片，未发现符合时间和贡献门槛的候选，0 个作者审阅入选、0 处 Books 写入。同期 arXiv 实际回放显示北京时间周日仍是 Fri 20 榜，Mon 23 榜首次可见于本窗外的已取回放。Qwen 有一项窗内可证公开合并，但只打印 PEFT 可训练参数；Meta 目录的 DinoSR 同日标签不把五月已公开的机制重新变成首发。若干机构的同期研究目录仍不可枚举，不能把上述结果写成机构或全网没有新发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 的官方 RSS](https://openai.com/news/rss.xml)读取 1,481 条带日期项；UTC 限窗 0，相邻 10-19 DALL·E 3 和 10-25 Frontier Model Forum；[同期 Research CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&from=20231021160000&to=20231022155959&output=json&filter=statuscode%3A200)空 | 受阻 | RSS 切片已核，缺同期 Research 目录或确切具名原件 |
| SRC-ANTHROPIC | [10-20](https://web.archive.org/web/20231020121307id_/https://www.anthropic.com/research) 与 [10-23](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research) 同期 Research 两端回放；两回放最新带日期研究均为 10-17 Collective Constitutional AI，次组 10-05 | 已检查 | 只判断被两份回放捕获的 Research 列表，不称覆盖未留存的短暂页面 |
| SRC-GOOGLE-AI | [DeepMind Pubs p8–9](https://deepmind.google/research/publications/page/9/)、[Research 10 月 Blog](https://research.google/blog/2023/10/)、[2023 Pubs](https://research.google/pubs/?category=2023) 实读；日期索引本窗无项，现行 Pubs 只约束年度 | 受阻 | 以同期 Google Research 可枚举目录，或具有本窗公开依据的具名技术原件，补不能判日的书目 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog p13–15](https://ai.meta.com/blog/?page=14) 与官方域日期/主题定点搜索；[09:44:03Z 同期原页](https://web.archive.org/web/20231022094403id_/https://ai.meta.com/research/)有 CDX 记录但回放 503。DinoSR 卡标 10-22；五月固定 v1 已有核心机制 | 受阻 | 需恢复该回放正文、同期可枚举目录或具名确版；不由存档索引声称覆盖 |
| SRC-QWEN | [技术主页](https://qwenlm.github.io/)，Qwen/Qwen-VL/Qwen-Audio 三个公开主档限窗；[PR #507](https://github.com/QwenLM/Qwen/pull/507) 公有事件和 patch 已核；HF 九仓含 VL-Chat 第二页，窗内 0 | 受阻 | 具名补丁已排除，仓库检查不替当窗 Research 目录；用同期研究索引或具名当日发布原件补 |
| SRC-DEEPSEEK | [近同期官网](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)仅 Coder；Coder/LLM 两主支限窗 0 | 受阻 | 本窗官网 Research 或带窗口和实际版本的早期技术发布原件 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)与实际 [MoonshotAI-Cookbook master](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/master/)；限窗提交组无项 | 受阻 | 同期 Kimi 技术发布索引或具名可定日原件；现行博客不代旧站 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问 | 受阻 | 仅用户明确恢复才重开，不计作零结果 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)，ChatGLM2/3 与 CogVLM 主支限窗 0 | 受阻 | 同期 Research 可定日目录或本窗官方制品发布；当前页不代完整历史 |
| SRC-BYTEDANCE-SEED | [研究页](https://seed.bytedance.com/en/research)与[官方 2023 题录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)；11 条全部读完，`has_more=false`，窗前最近 10-20 SALMONN、窗后 11-18 | 受阻 | 回填目录窗内 0；同时代原始公告或发布账，而非回填时间，才扩大结论 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与 ERNIE develop、release/v1.5 限窗组均空 | 受阻 | 旧站同期技术目录或与 10-17 已知产品公告不同的本窗模型技术原件 |
| SRC-XIAOMI-MIMO | [小米港交所季度文件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)和[官方 MiMo 仓](https://github.com/XiaomiMiMo/MiMo)的发布记录均将该研究线定位至 2025 年 | 不适用 | 仅此注册来源，不对 2023 年其他小米 AI 工作下结论 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术 Blog](https://agent.minimax.io/docs/techblog)、[公开仓](https://github.com/orgs/MiniMax-AI/repositories)及[公司时间线](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf#page=204)；没有找到同期 abab 研究发布账 | 受阻 | 以早期 abab 带日期的官方技术报告或完整可枚举的同期目录恢复；不是由搜索无结果认定未发布 |
| SRC-ARXIV | [窗内 11:32:47 UTC 回放](https://web.archive.org/web/20231022113247id_/https://arxiv.org/list/cs/new) 实读 Fri 20：New #1–334、Cross #335–382、Replacement #383–638；另核窗内早段和窗后 2:37，随后 [10-23 01:35:49 UTC](https://web.archive.org/web/20231023013549id_/https://arxiv.org/list/cs/new) 已变 Mon 23。周日晚美东例行发布在北京时间周一 | 已检查 | 只覆盖常规公告；有异常批次或单篇当窗公开的官方凭证才定点重开 |

查询参数、样本和时区见 [当日来源](../_sources/daily-20231023/SOURCES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无已确认当窗且通过贡献筛选的材料；未把周五公告、周一公告、目录重挂或日志补丁列入候选表。

## 4. 证据与知识整合

- [Qwen PR #507](https://github.com/QwenLM/Qwen/pull/507)：[00Z 公开事件](https://data.gharchive.org/2023-10-22-0.json.gz) `32746502837`、`32746502892` 将 10-22 00:30:27 UTC 的合并和推送绑定到 `10c3ceee…`；[确版补丁](https://github.com/QwenLM/Qwen/commit/10c3ceee394449f7db87eb09e5a4c10c7ace0990.patch)仅在 `get_peft_model` 后加可训练参数打印，不改变参数选择、梯度开关、训练目标或部署接口。属当窗但未达贡献准入，不写 Ch29。
- [Meta DinoSR 卡片](https://ai.meta.com/research/publications/dinosr-self-distillation-and-online-clustering-for-self-supervised-speech-representation-learning/) 与 [五月 v1](https://arxiv.org/pdf/2305.10005v1)：v1 §§3.2–3.3 和表 1 已有教师特征在线聚类、离散目标驱动学生及 ABX 测试；[版史](https://arxiv.org/abs/2305.10005)下一版为 2024-01-16。现行出版卡未证明本窗新增确版或实验。按同家族再索引排除，不添加 Ch23 条目；若能认证当天可获得的新技术附件，只重开该差额。

## 5. 缺口与下一步

本窗已检查所列可访问切片，无剩余可执行的候选审阅或 Books 工作。外部终态保留项见 §2：OpenAI Research、Google Research、Meta、Qwen、DeepSeek、Kimi、Z.ai、Seed、ERNIE、MiniMax 的本窗同期覆盖各自受限。收到目标窗内可枚举的首方目录、或绑定发布时间与内容版本的具名官方技术原件，只定点重开相应来源；缺口不用于正面证据、Books 或宣称无遗漏。暂停项仅用户明确恢复后重开。

## 6. 复核

复核者：主对话（非本日作者）。

结论：通过

复核读取了同期两个 Fri 20 回放（各 638 条）和独立取回的 [窗后 Mon 23](https://web.archive.org/web/20231023153342id_/https://arxiv.org/list/cs/new)，确认例行发布落到窗外，不用后一榜向前补候选。审了两条具名排除全部：Qwen 公开合并/推送同秒，固定补丁仅为日志；Meta 当前卡与五月固定稿同核心，ABX 数已见于五月。分层核了 RSS 日期、同期档及回填 API 的范围，不把源级缺档视为零；因此纠正 OpenAI 单 RSS 定义和 Meta 503。未使用暂停入口，没有 Books 写入或实测。Markdown 与 V3 结构校验通过；机器检查不代上述语义判断。
