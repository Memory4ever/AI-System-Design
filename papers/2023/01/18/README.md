# Daily Research — 2023-01-18

**规范：** V3
**窗口：** 2023-01-17 ～ 2023-01-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:53:59+08:00

## 1. 结论

推荐训练中，把稀疏嵌入和稠密网络分别写日志，能把一部分备份移出训练关键路径；但日志都已持久化，未必代表它们来自同一个训练步。

arXiv 公告中的 291 项仍归前窗，机构切片无新增。由后续交叉核日补回 IEEE 原刊 1 个家族，已完成标准审阅，仅报告，未改书。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；未定位当日主线发布 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [官方 CS 公告](https://web.archive.org/web/20230117100216id_/https://arxiv.org/list/cs/new)；1 月 17 日两次 UTC 快照三段均停于 Mon, 16 Jan 23，1–291/291 与前窗同一批；[次批](https://web.archive.org/web/20230118103359id_/https://arxiv.org/list/cs/new) 三栏已是 Wed, 18 Jan 23，未见 17 日批次，见[筛选](../_sources/daily-20230118/SCREEN.md) | 已检查 | 限清单主题 |
| 表外：[IEEE Micro](https://ieeexplore.ieee.org/abstract/document/10018437) | 查同题、相同机制及 DOI 10.1109/MM.2023.3237548，Date of Publication: 17 January 2023；采用日级字段，不以 3–4 月卷期或后到 arXiv 公告替换 | 已检查 | 仅定点核此稿 |


## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Failure Tolerant Training With Persistent Memory Disaggregation Over CXL](https://ieeexplore.ieee.org/abstract/document/10018437) | 2023-01-17 | 推荐训练的稀疏与稠密状态可采用不同持久化节奏，但需区分可恢复与同一步恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖特定推荐负载的容错目标 |


## 4. 证据与知识整合

### [Failure Tolerant Training With Persistent Memory Disaggregation Over CXL](https://ieeexplore.ieee.org/abstract/document/10018437)

IEEE Micro 同题原文摘要明确了 CXL 近存检查点及跨批次放宽；细节据[作者稿 v1](https://arxiv.org/pdf/2301.07492v1) 图 7–9、11，不假定期刊排版逐字相同。按稀疏索引先把待更新的旧向量写入撤销日志，持久化后再原地更新；MLP 参数另行传输和标记。基础流程在两类日志均已持久化后才清旧检查点。放宽方案让 MLP 日志跨批次完成，受测精度容忍错位，并未证明故障后恢复到同一步或逐位复现。

表 1 与图 11 比较 SSD、PMEM、PCIe 和分阶段 CXL 方案。训练与日志重叠可减轻等待，但最终方案还改变读写依赖，不能将整体收益全归给日志。FPGA 原型用 DRAM 延迟模拟 PMEM、回放 3090 的计算周期，RM1–3 使用随机输入、RM4 用 Criteo。日志空间、传输和容错验证仍付费，不推广到任意大模型训练。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。



## 6. 复核

复核者：主协调者（独立于 jan_c）

结论：通过

回查两份 17 日存档及次批的三栏日期，旧批未轮换后直接进入 18 日。核 RSS、Atom 的本窗日期及 Meta、GLM 目录边界；未重审前批或未恢复的机构记录。增量核 IEEE 的 Date of Publication、TrainingCXL 作者稿的分批日志与放宽条件，非同步恢复，未重复采用。 V3 单份校验通过。
