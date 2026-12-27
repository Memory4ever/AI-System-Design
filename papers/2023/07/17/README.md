# Daily Research — 2023-07-17

**规范：** V3
**窗口：** 2023-07-16 ～ 2023-07-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T21:11:00+08:00

## 1. 结论

本窗收录一个表外制品家族：OpenLLaMA 3Bv2 PyTorch 权重公开，作者表中同规模两个模型的训练数据从单一开源组合库换成新的数据混合，任务结果并不齐涨。证据不分离数据组件的影响，不改 Books。arXiv 三份窗内可解的实际原件均为周五旧榜，未把 ChatGLM2 INT4 的提交时间当公开日。新增候选及来源行更正已通过独立定点回读。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,481 条，窗口 0，邻接 07-07/18；Research 精确窗 CDX 重取成功但无索引条。 | 受阻 | 旧 Research 日档未恢复；RSS 不代全站。 |
| SRC-ANTHROPIC | [窗前 Research](https://web.archive.org/web/20230714220622/https://www.anthropic.com/research)已读；本窗 Research 精确 CDX 重取成功为空；旧 News 回放未恢复。 | 受阻 | 需本窗可裁日原件；窗前选编不代。 |
| SRC-GOOGLE-AI | [Research 7 月档](https://research.google/blog/2023/07/)两页同序共 9 篇，07-13/18 夹窗；取[窗内 20:58:06Z Publications 原页](https://web.archive.org/web/20230715205806id_/https://research.google/pubs/)，只有五条旧资源，无档期论文列表；DeepMind 新闻定点无主线新条、旧 Publications 精确 CDX 成功为空。 | 受阻 | 待同期有日期的论文目录或具日原件，不能由旧资源页证明无发布。 |
| SRC-META-AI | [04:12:24Z FAIR](https://web.archive.org/web/20230716041224id_/https://research.facebook.com/)六张策展卡，非每日出版索引；Publications 精确窗 CDX 重取成功为空。 | 受阻 | 需具日出版索引或原件。 |
| SRC-QWEN | 旧博客精确 CDX TLS；Qwen/Qwen-VL 两 main 的过滤无需新增条目。 | 受阻 | 需同期官档或作者确日制品。 |
| SRC-DEEPSEEK | 官方根精确 CDX TLS，DeepSeek-Coder main 日期筛选为空。 | 受阻 | 需同期官方原件。 |
| SRC-MOONSHOT | Kimi Blog 同窗 CDX TLS，两个官方站点分支同窗过滤为空。 | 受阻 | 需日期明确的旧研究/发布原件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，无访问。 | 受阻 | 仅用户解除后重开。 |
| SRC-ZAI | Research 精确 CDX TLS；ChatGLM-6B main 空，ChatGLM2-6B 有一条 README；作者 HF INT4 仓另有三条修订，已对照实际 diff。 | 受阻 | 需修订束当期可验证公开日，非仓初建或提交钟。 |
| SRC-BYTEDANCE-SEED | 英文论文两页 10+1，末页无 token，06-13/08-28 夹界；英文 Blog 年筛 0。 | 受阻 | 旧出版目录精确 CDX TLS；当前回填不代当时目录。 |
| SRC-BAIDU-ERNIE | 中文技术博客精确 CDX TLS，ERNIE main/develop 日期筛选为空。 | 受阻 | 需当期可裁日技术目录。 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)，首个开放 MiMo 推理模型为 2025-04。 | 不适用 | 仅这条模型线。 |
| SRC-MINIMAX | 中文技术博客精确 CDX TLS，MiniMax-01 main 日期过滤为空。 | 受阻 | 需同期技术索引或具名发布。 |
| SRC-ARXIV | [两份中/末及一份窗后真实原件](../_sources/daily-20230717/DISCOVERY.md#arxiv-原榜)，独核补实取[窗首版](https://web.archive.org/web/20230715160746id_/https://arxiv.org/list/cs/new)，三份窗内正文同序为旧版 225/39/130；指定登记补检为零。 | 已检查 | 窗内 CDX 第三类响应摘要的代表回放为 429，未读该类；不保证无个别更正或例外。 |
| 表外：[OpenLLaMA 作者项目](https://github.com/openlm-research/open_llama/blob/6e7f73eab7e799e2464f38ed977e537bae02873e/README.md) | 作者确版 README、权重上传树和本窗 HF 公开 PR；只处理 OpenLLaMA 3Bv2 PyTorch 首个制品。 | 已检查 | 确版 README 的小节误写 3Bv3、标日未带时区；不据此更改其它模型或宣布 EasyLM 精确公开日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenLLaMA 3Bv2 PyTorch 首个制品](https://huggingface.co/openlm-research/open_llama_3b_v2/tree/9b2258956245f94a09f3fd05e127572939072989) | 2023-07-16 | 同规模第二次数据混合公开训练制品，作者逐任务结果有异向，不能把新版或个别任务提升当作可迁移选配比结论；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch27 已要求按目标任务与受控预算比较数据混合；制品与报告表不是单组分干预。 |

## 4. 证据与知识整合

### [OpenLLaMA 3Bv2 PyTorch 首个制品](https://huggingface.co/openlm-research/open_llama_3b_v2/tree/9b2258956245f94a09f3fd05e127572939072989)

[仓初建](https://huggingface.co/api/models/openlm-research/open_llama_3b_v2)为 00:39:43Z，[权重上传](https://huggingface.co/openlm-research/open_llama_3b_v2/commit/9b2258956245f94a09f3fd05e127572939072989)为 00:45:02Z，树中同时见 config、tokenizer 和 `pytorch_model.bin`。[公开转换 PR #1](https://huggingface.co/api/models/openlm-research/open_llama_3b_v2/discussions/1)已在 08:53:54Z 使用同仓制品，原提交属于 [PR 父链](https://huggingface.co/api/models/openlm-research/open_llama_3b_v2/commits/refs%2Fpr%2F1)。这些独立边界都落在北京 07-16；只认本次 PyTorch 权重发布，不推 EasyLM、网页或项目的统一首发时刻。

[确版 README 的 Training 与 Evaluation](https://github.com/openlm-research/open_llama/blob/6e7f73eab7e799e2464f38ed977e537bae02873e/README.md)解释，v1 按 RedPajama，v2 换为 Falcon RefinedWeb、StarCoder 和剩余指定 RedPajama 域的混合。表中 3B 对 3Bv2 的 HellaSwag accuracy 0.49→0.52，ARC Challenge normalized accuracy 0.37→0.36，说明即使同为标称 3B/1T，发布时的任务比较也有取舍。使用作者指定 lm-evaluation-harness；精确每域配比、等算力配对及对照重复次数未确认，不把任何差值归因单独数据源，未跑模型或权重。只在日报保留可复查制品与口径反例；[Ch27「数据分布就是优化权重」](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)已有 mixture、分项评价与匹配预算的设计分责。

ChatGLM2 INT4 的[定点源码差额](../_sources/daily-20230717/DISCOVERY.md#chatglm2-int4差额和日期分开)包括按展平激活行数选择执行分支、prefix 投影边界和 tokenizer 输出清理；不支持本窗公开日或性能，不进候选或 Books。

## 5. 缺口与下一步

- **当前可执行：** 无。OpenLLaMA 新段、Books 仅报告及 §2 恢复后的来源行已[通过独立回读](../_sources/daily-20230717/INDEPENDENT_REVIEW.md#最终回执)。
- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** [ChatGLM2 INT4](https://huggingface.co/zai-org/chatglm2-6b-int4/commit/5579a9f4c07b1dde911efedfba78af372aacd93a)缺将这组三修订绑定到确日的作者 release 或平台公开事件，只在取得同版本同期原件时重开该材料。arXiv 未恢复的响应类需可解同窗原榜证明有区别才重开。§2 其它历史缺档只在取得对应机构的同期日期索引、确日原件或用户解除停源时重开对应行。

## 6. 复核

复核者：历史 Daily 独立复核（当前对话，非本日作者）
结论：通过

[整日独立回执](../_sources/daily-20230717/INDEPENDENT_REVIEW.md#最终回执)：复用原榜、机构与 ChatGLM2 INT4 排除的已核证据；定点回读唯一候选的确版、日期、5 分标准审阅、Ch27 仅报告及更正后的来源行。§5 只有已隔离保留项，无可执行差额，无 Books 写入或写后复核事项。

机器校验：本日 V3 结构与一致性校验通过，不替代上述独立语义复核。
