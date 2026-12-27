# Daily Research — 2023-05-08

**规范：** V3
**窗口：** 2023-05-07 ～ 2023-05-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:42:00+08:00

## 1. 结论

本窗三次 arXiv 综合页回放均是 05-05 期，523 个有序 ID 一致；窗后的 05-08 期独立，不将其计入 05-07。一个模拟器输出不一致的具名用户案例有本窗时间，但缺可比实验和已核缺陷，项目答复又实际在下一北京时间日。限定来源内无候选、候选审阅或 Books 写入，经独立复核；未恢复的机构目录不判零。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)1,492 个带日期条目按 BJT 转换，本窗无 News 项；[Research](https://openai.com/research/) 的当窗精确 CDX 空。 | 受阻 | News 不是 Research；需 05-07 可按日定位的原 Research 目录。 |
| SRC-ANTHROPIC | [同期邻近 Research](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)与[旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)可见 05-04 早项；当窗 Research 精确 CDX 空。 | 受阻 | 后取切片不能替代当日研究列表。 |
| SRC-GOOGLE-AI | [Google Blog Atom 日期查询](https://blog.research.google/feeds/posts/default?published-min=2023-05-06T16%3A00%3A00Z&published-max=2023-05-07T16%3A00%3A00Z&max-results=50)实际为 0；[Google Pubs](https://research.google/pubs/)及[旧 DeepMind Pubs](https://www.deepmind.com/research/publications)精确 CDX 空。 | 受阻 | 只能关闭该 Blog 入口，缺同期两个 Publications。 |
| SRC-META-AI | [FAIR 旧 Publications](https://ai.facebook.com/research/publications/)当窗 CDX 空，模型/多模态主题定日搜索未见相应原件。 | 受阻 | 无同期分页记录。 |
| SRC-QWEN | [Qwen 项目入口](https://qwenlm.github.io/)当窗精确 CDX 空；[04-11 技术发布线索](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)只确定已有模型。 | 受阻 | 缺 05-07 的模型架构、训练、推理原件。 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)当窗精确 CDX 空。 | 受阻 | 缺目标日 Research 同期页或官方发布。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)当窗精确 CDX 空。 | 受阻 | 无当日长上下文、模型或 Agent 记录的同期材料。 |
| SRC-TENCENT-HUNYUAN | 按授权暂停，未访问。 | 受阻 | 只在用户解除暂停时重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当窗 CDX 空；[ChatGLM-6B 主分支可达历史](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-05-06T16%3A00%3A00Z&until=2023-05-07T15%3A59%3A59Z)实际逐提交日期过滤，368 条中落窗 0。 | 受阻 | 仅主分支存留历史，不代替当窗 Research 或公开时间记录。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四切片 11/0/0/0 均至终页，11 项 PublishDate 无 05-07。 | 已检查 | 只覆盖现行年筛。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)当窗 CDX 空；[ERNIE 的五个旧分支](https://github.com/PaddlePaddle/ERNIE/branches)已取得 Git 历史，可达提交并集 512，提交 UTC 时间落窗 0。 | 受阻 | 没有把仓库提交和技术发布混为一谈；仍缺同期技术目录或带公开日期的旧发布原件。 |
| SRC-XIAOMI-MIMO | [小米 MiMo 官方首次开放推理模型时间](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)在 2025-04。 | 不适用 | 限 MiMo 公开项目。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)当窗 CDX 空。 | 受阻 | 无同期模型研究技术列表。 |
| SRC-ARXIV | [窗首](https://web.archive.org/web/20230506162147id_/https://arxiv.org/list/cs/new)、[窗中不同摘要指纹捕获](https://web.archive.org/web/20230507060019id_/https://arxiv.org/list/cs/new)、[窗末](https://web.archive.org/web/20230507155824id_/https://arxiv.org/list/cs/new)实读均为 Fri 05-05 期，窗后公告实读为 Mon 05-08；登记空旁证。 | 已检查 | 仅综合公告时间边界，不声称检索已穷尽。 |
| 表外：[IBM AIHWKIT Q&A](https://github.com/IBM/aihwkit/discussions/504) | 点验用户报告及两个答复的原始时间戳；05-07 BJT 只有前者。 | 已检查 | 单例无同配置复跑或官方缺陷确认；答复不回填当窗。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

[IBM AIHWKIT 用户报告](https://github.com/IBM/aihwkit/discussions/504)只观测单个 PyTorch/模拟器设置，不能从相同输入推定权重映射、随机过程或模拟设备设置均相同，也没有新方法或经验证反例。两条官方仓答复在 05-08 BJT，不借其解释把单例升级为 05-07 的机制证据。无 Books 更新。

## 5. 缺口与下一步

- 本窗终态保留项：§2 受阻研究目录。获得可精确切至 BJT 05-07 的第一方正文、可读旧目录分页或有效研究批次时定点重开具体来源；不用于正面证据、Books 或无遗漏断言。
- 本窗终态保留项：Hunyuan 未扫描，只有用户解除暂停再定点重开，不作采用证据、Books 或覆盖无遗漏判断。

窗外线索：AIHWKIT 项目答复属 05-08 BJT，可由 05-09 日报按贡献门槛另判，不挪回本窗。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[独立复核记录](../_sources/daily-20230508/FINAL_INDEPENDENT.md)复算三份 arXiv 原页、查对 IBM 原帖与两个窗外答复时间，复验日期查询、官方仓历史与来源限制。无候选进入证据阶段、无 Books 写入。
