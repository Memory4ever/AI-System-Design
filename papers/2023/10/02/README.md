# Daily Research — 2023-10-02

**规范：** V3
**窗口：** 2023-10-01 ～ 2023-10-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T10:56:11+08:00

## 1. 结论

在可核验的当窗来源切片和具名线索中，没有项目主线材料通过公开日期和贡献两道准入；入选 0 个材料家族，未启动单篇证据审阅，没有可据以更新 Books 的命题。同期 arXiv 日程和左界前的官方回放共同支持本窗没有**例行**公告，不能扩展为无异常公告、无其他首发或全部机构目录已恢复。

## 2. 来源覆盖

北京时间 10-01 对应 UTC `[2023-09-30T16:00Z, 2023-10-01T16:00Z)`。实际入口、边界字段和筛选依据见 [DISCOVERY](../_sources/daily-20231002/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 现目录和 News RSS 1,459 条已解析；本窗无 RSS 条目，具名 DALL·E 3 system card 为 10-03 | 受阻 | 现目录和 RSS 不能代替同期 Research 的完整日期切片 |
| SRC-ANTHROPIC | Research 现主题目录；Amazon 合作 09-25、字典学习报告 10-05，两件均核官方原页 | 受阻 | 缺当窗按日期可停的历史 Research 目录 |
| SRC-GOOGLE-AI | DeepMind Research、Google Publications 现目录；Google Research Blog 两份月档最邻近卡片为 09-28 和 10-09，DeepMind Open X-Embodiment 公告 10-03 | 受阻 | Blog 月档已检查，DeepMind 和 Research 论文目录的本窗公开事件切片未恢复 |
| SRC-META-AI | FAIR 现 Research 与 Blog 索引；Meta AI/Emu 具名官发 09-27，页面标更新 2024-01-10，均窗外 | 受阻 | 缺 FAIR 同期带公开日的技术发布目录 |
| SRC-QWEN | 官方初代仓发布日志、Qwen/Qwen-VL 默认分支本窗 commits（均空）；同版 Qwen Technical Report 的 arXiv 联合约束为 09-29 | 受阻 | 已核具名报告与该分支切片，初代团队历史发布目录未恢复 |
| SRC-DEEPSEEK | 官方现站和 DeepSeek-Coder 仓；仓资源创建于 10-20，且本窗默认分支查询空 | 受阻 | 晚建的一个仓不能证明机构同期无发布 |
| SRC-MOONSHOT | Kimi Platform Blog 仅恢复现站入口；Kimi-k1.5 仓本窗提交查询空，官方域定日补检未获当窗具名正文 | 受阻 | 缺早期官方有日原件或目录，后代仓不作代替 |
| SRC-TENCENT-HUNYUAN | 维持授权暂停，未访问清单入口，也未用替代入口恢复该来源 | 受阻 | 解除暂停后仅重开该源 |
| SRC-ZAI | 智谱现 Research；ChatGLM2-6B、ChatGLM3、CogVLM 三仓默认分支本窗空，ChatGLM3 仓 10-26 创建 | 受阻 | 分支切片不代表历史 Research 全目录或早期制品 |
| SRC-BYTEDANCE-SEED | 官方 2023 论文接口美区沿 `count=3` 升、降序分别跑完 cursor 0→3→6→9；10-01 落在 09-09 与 10-20 之间，两顺序均返回完整相邻页。 | 受阻 | 该返回的缺位只发生在 11-28 以后的最新页，不遮挡所见 10 月切片；现目录和无法重建的中文切片仍不能代同期首发索引。 |
| SRC-BAIDU-ERNIE | 文心现 Blog、ERNIE 默认分支本窗查询空；百度官方发布视频与当事说明将具名 ERNIE 4.0 定在 10-17 | 受阻 | 缺 2023 当窗研究目录；官方发布日只关闭该具名项 |
| SRC-XIAOMI-MIMO | 小米公司 [官方历程](https://www.mi.com/global/about/) 把 MiMo 系列发布列在 2025 年 | 不适用 | 只针对该注册来源，不推及其他小米研究 |
| SRC-MINIMAX | 英文、中文官方博客及 Agent 技术博客现入口，限定 Abab、架构与上下文查找同期内容 | 受阻 | 未恢复 2023-10-01 同期官方技术目录或具名正文 |
| SRC-ARXIV | 同期官方时钟、12 类共享公告入口；临近左界 `cs/new` 回放仍为 09-29 的 New/Cross/Replace；窗内无名义批次 | 已检查 | 无本窗完整 `cs/new` 时点原榜；不据左界样本排除所有非例行事件 |
| SRC-LLAMA-CPP | 核 [#3412](https://github.com/ggml-org/llama.cpp/pull/3412)、[b1299 官方发行](https://github.com/ggml-org/llama.cpp/releases/tag/b1299)和其 [CUDA 成品](https://github.com/ggml-org/llama.cpp/releases/expanded_assets/b1299)。 | 已检查 | 主干合并与两份成品均在本窗，采用的改动字节与前窗已公开版本一致；新旧发行均有两套 CUDA 包，无新增兼容或默认选择；绝对速度读数未配对。 |
| SRC-OPENREVIEW | 定点核 ICLR 2024 近邻时间表：09-28 AoE 是截稿，窗内处 AC bidding，11-10 才有公开评审里程碑；不将截稿当批量公开 | 未触发 | 官方指南未给 10-01 批量公开，API 补查返回验证挑战；若取得本窗独立公开事件再触发 |

其余按需来源没有本窗的新评测、会议论文发布、重大版本或候选依赖信号。检查了近邻 MLPerf v3.1 和 JAX 0.4.17 的公告日期，均窗外；不进行每周来源扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

在已检查的原始切片内没有本窗准入家族。缺失目录仍是外部保留项，不计作“0 命中”。

## 4. 证据与知识整合

没有当窗拟采用的技术主张，不把窗外 Qwen 报告、两个同名 SEED 项目、DALL·E 3 system card 或 Open X-Embodiment 当作本窗证据。Books 判断已执行：没有新增、修正或反证需要编辑唯一 owner，不写入书稿。

## 5. 缺口与下一步

- 本窗终态保留项：OpenAI、Anthropic、Google、FAIR、Qwen、DeepSeek、Moonshot、智谱、字节、文心和 MiniMax 的历史档案限制各列于 §2；需带本窗可验证日期的同期研究目录、公开正文或可定界的版本记录。字节只待同期目标日官方目录或正文，不把已定位在 11 月末之后的目录缺位当本窗待办；混元仅在用户解除暂停后重开该行。未恢复的目录不用于正面证据、Books 或无遗漏断言。上述材料到达后定点重开对应来源及受影响材料。
- arXiv：常规排榜已经按同期时钟和左界前完整榜核对；只有取得窗内原榜、正式异常通知或具名公告原件时，才进一步核验可能的非例行事件。ICLR 如果取得本窗确实开放的公开批次或具名材料与日期，只重开该事件，不读整届旧投稿。
- 窗外归属（不阻塞本窗）：[Qwen v1](https://arxiv.org/abs/2309.16609v1) 的 arXiv 公告落 09-29，保留作者早期正文线索于其原日期；[数据管理 SEED v1](https://arxiv.org/abs/2310.00749v1) 的 arXiv 联合约束落 10-03。作者对视觉 SEED-LLaMA 的技术报告发布说明标 10-02；不是字节 Seed 的发布，也不是当窗技术结论。只在各自真实归属的报告处理，不迁移既有候选。

## 6. 复核

复核者：Codex / h23_1002_review；h23_1002_pr_delta（具名工程事件补检）
结论：通过

非作者重新读取 2023 年 arXiv 同期日程和左界前原榜，重算 327 New / 52 Cross / 203 Replacement 均在窗外；抽检 Qwen 与数据管理 SEED 的 v1/DOI、OpenAI、Anthropic、Google、Meta、LLaVA 作者材料及 ICLR 触发。字节复点双向共八页，把最新页缺位从目标日期的可执行工作中区分出来；终态限制不作覆盖担保。无入选候选、无 Books 写入。V3、链接和日期窗口校验用于检查结构，不替代语义验收。

对跨窗具名触发另让非作者复核了合并时钟、唯一改动文件的散列、实际发布成品及 A100 作者测量口径。b1299 是首次分发这段已公开实现，不是新的执行机制或构建渠道，故不重复入选。
