# Daily Research — 2025-06-16

**规范：** V3
**窗口：** 2025-06-15 ～ 2025-06-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:45:27+08:00

## 1. 结论

在已核到的入口中，未确认符合本窗及贡献门槛的材料：入选 0、审阅完成 0、Books 改动 0。arXiv 的常规公告批次跨过目标日；CVPR 的 6 月 15 日展示与录像通知也不是论文首次公开。两者均不能替代对模型、权重和技术报告的独立核验。

MiniMax-M1-80k 的权重和配置 commit 时间落入本窗，但无法证实当日已开放下载；公告和技术报告的可核日期在窗外。该工件日期与用户要求停止核查的腾讯混元来源分别隔离，不用于当日结论或覆盖保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 及模型/训练/Agent 主题日期查询，核到 [o3-pro](https://openai.com/index/introducing-o3-and-o4-mini/) 6 月 10 日更新及 [ChatGPT 发布记录](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 6 月 13、16 日的相邻条目。 | 已检查 | 日期查询不等于全站历史档案。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 的模型与 Agent 日期查询；6 月 13 日 [多 Agent 研究系统](https://www.anthropic.com/research/multi-agent-research-system) 是窗外作者披露。 | 已检查 | 日期查询不等于全站历史档案。 |
| SRC-GOOGLE-AI | [Research 六月归档](https://research.google/blog/2025/06/) 扫到相邻 6 月 6、23 日，[DeepMind](https://deepmind.google/blog/) 日期主题查询与 [Google at CVPR](https://research.google/conferences-and-events/google-at-cvpr-2025/) 6 月 14、15 日相关活动并读。 | 已检查 | 展览、议程不作模型首次公开证据。 |
| SRC-META-AI | [研究目录](https://ai.meta.com/research/) 的 FAIR 模型、生成与世界模型日期切片，对照 [V-JEPA 2](https://ai.meta.com/research/publications/v-jepa-2-self-supervised-video-models-enable-understanding-prediction-and-planning/) 6 月 11 日与 [Seamless Interaction](https://ai.meta.com/blog/seamless-interaction-natural-conversational-dynamics) 6 月 27 日原件。 | 已检查 | 日期索引不保证召回所有历史工件。 |
| SRC-QWEN | [博客第 2 页](https://qwenlm.github.io/blog/page/2/) 跨过本窗：6 月 5 日 Qwen3 Embedding、6 月 26 日 Qwen VLo；补看对应组织新库日期。 | 已检查 | 新库筛查不证明已有仓库的全部历史实现状态。 |
| SRC-DEEPSEEK | [官方模型透明度目录](https://deepseek.com/en/transparency/)、[R1-0528 公告](https://www.deepseek.com/en/news/r1-0528/) 和官方组织 6 月 14–16 日新库定点查询，主题为架构、训推效率。 | 已检查 | 未作已有仓库的普通提交全扫。 |
| SRC-MOONSHOT | [Kimi 平台日志](https://platform.kimi.com/blog/posts/changelog) 和官方组织 6 月 14–16 日新库；[Kimi-Dev-72B 的工件记录](https://huggingface.co/api/models/moonshotai/Kimi-Dev-72B/commits/main) 为窗后。 | 已检查 | 不将仓库创建日作为公开权重日期。 |
| SRC-TENCENT-HUNYUAN | 按用户指示停止本源核查；未发起该入口或替代入口的检查。 | 受阻 | 本窗不宣称本源零命中；不自动重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布目录](https://docs.z.ai/release-notes/new-released)，围绕 GLM 模型、推理与 Agent 查日期；补查 `zai-org`、`THUDM` 新库及两代 GLM 卡的时间边界。 | 已检查 | 当前 Research/发布目录不是 2025 年逐日快照。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[CVPR 团队预告](https://seed.bytedance.com/en/blog/meet-seed-at-cvpr-2025-12-papers-accepted-and-2-talks)、[Ark 六月发布记录](https://docs.volcengine.com/docs/ark/model-release-announcement-2025?lang=zh)及候选 [技术介绍](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)，区分版本后缀、系列首发与方法披露。 | 已检查 | `250615` 不是可独立采用的公开日期。 |
| SRC-BAIDU-ERNIE | [中文技术博客第 2 页](https://ernie.baidu.com/blog/zh/page/2/) 到末页，最早可见文章为 [6 月 30 日 ERNIE 4.5 开源](https://ernie.baidu.com/blog/zh/posts/ernie4.5/)；与[官方仓库](https://github.com/PaddlePaddle/ERNIE)的公开版本线索对照。 | 已检查 | 博客最早可见日不等于此前没有任何发布。 |
| SRC-XIAOMI-MIMO | [官方 Paper 目录](https://mimo.xiaomi.com/) 的 2025 相关段和 [MiMo](https://github.com/XiaomiMiMo/MiMo)、[MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL) 项目，对照 5 月 30 日 RL 和 6 月 4 日 MiMo-VL 论文线索。 | 已检查 | 新库和具名工件补检，不遍历旧仓普通提交。 |
| SRC-MINIMAX | [中](https://www.minimax.cn/news/minimaxm1)、[英文公告](https://www.minimax.io/news/minimaxm1)日期与 [M1-80k 工件历史](https://huggingface.co/MiniMaxAI/MiniMax-M1-80k/commits/main)、[M1 论文](https://arxiv.org/abs/2506.13585v1)逐项区分；6 月 18 日 [Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) 在窗外。 | 受阻 | 仅 M1-80k 两个历史 commit 的当时公开可见性未证；不影响公告、论文的窗外判断。 |
| SRC-ARXIV | [当时公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、本窗 `arxiv.content` 登记查询与 6 月 16 日批次对照；按模型/训练、推理系统、Agent 和多模态主题定点核验提交/修订混淆样本。 | 已检查 | 常规公告为空；不能推断同家族其他工件从未公开。辅助 Atom 提交查询返回 429。 |
| 表外：[CVPR 2025](https://cvpr.thecvf.com/Conferences/2025) | 实际触发：会议最后一天及录像通知。读公告、[活动录像索引](https://cvpr.thecvf.com/Conferences/2025/Videos)和 [6 月 15 日展示索引](https://openaccess.thecvf.com/CVPR2025?day=2025-06-15)主线切片；用多模态对齐、DiT 量化、VLA 数据评价三件原始材料核验。 | 已检查 | 局部标题与出版事件核对，不把展示日或录像通知当新论文日期，不扫整会。 |

查询、停止范围、原字段和具名排除见[来源记录](../_sources/daily-20250616/RESEARCH_20261123.md)。未另扫每周来源；本次未发现需要进入清单内按需来源的具名触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。未确认本窗有足以入选的公开事件；MiniMax-M1-80k 不以 commit 代替当时的公开可见性。

## 4. 证据与知识整合

无当窗候选，不评分、不作实验采用或 Books 修改。本日保留的判断仅限资料归档：模型权重、技术报告、论文 v1、会场展示和修订提交不是同一事件。带日期的 commit 能定位应恢复的具体版本，不能替代该版当时已公开的证据。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得相应材料或授权后定点重开。

- 本窗终态保留项：MiniMax-M1-80k 的 [权重](https://huggingface.co/MiniMaxAI/MiniMax-M1-80k/commit/87724ce0ee0d6f400abc5d8ba10a791edea8c19d)和[配置](https://huggingface.co/MiniMaxAI/MiniMax-M1-80k/commit/f8a800866f2cef7b11181d0ca116f3f150174e9a)的当时可见性。只在取得 Hugging Face 对应仓公开状态变更时点，或同期有可信时间戳、指向对应快照的公开可读/可下载记录时定点重开。现有 Git/HF 日期与 6 月 16 日作者公告都不能证明 6 月 15 日已经开放；不用于候选、性能结论、Books 或零遗漏断言。
- 本窗终态保留项：`SRC-TENCENT-HUNYUAN` 遵从用户停查，未经明确授权不重开；不将任一替代入口作为补证，也不视为零命中。

窗外线索仅供真实日期的独立任务定位：MiniMax-M1 官方公告、HF 技术报告入库均为 6 月 16 日所见事件；其 arXiv v1 公告联合证据指向北京时间 6 月 17 日。其余 arXiv 样本的日期处置见来源记录，不搬入本窗，不冒充已审重复项。

## 6. 复核

复核者：主智能体（独立于本日作者 day_20250616）
结论：通过

复核全部 14 个每日来源行、CVPR 触发行及对应收集边界，未把辅助查询当作无遗漏证据。重取 2025 年生效的 arXiv 公告规则及 DataCite 正负对照（本窗 0 条登记、相邻批次 1033 条原始登记）；核对 4 个具名 arXiv 日期处置，不把 v1 DOI 用于 v2。直接比对 CVF 当日展示索引中的三件条目及 Q-DiT 的 2024 年精确初版；抽查 MiniMax 的三个原始 commit 字段与 6 月 16 日作者公告，当前可见不能证明历史可见。逐项核对两项隔离边界，未访问停查源。没有候选或 Books 写入，语义验收与 V3 结构检查分开执行。
