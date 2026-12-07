# Daily Research — 2026-08-23

**规范：** V3
**窗口：** 2026-08-22T09:00:00+08:00 ～ 2026-08-23T09:00:00+08:00
**窗口说明：** 按 2026-11-21 恢复年度增量补查的授权，保留原滚动窗口及其已有日期、链接、评分与有效证据；只按北京时间自然日补漏，不移动原归属。
**补充窗口：** 2026-08-22 ～ 2026-08-22
**冻结候选日期：** [补查前原稿](../_sources/daily-20260823/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T20:29:34+08:00

## 1. 结论

原滚动窗口的历史验收和零候选保留在[原稿](../_sources/daily-20260823/baseline-before-supplement-20261121.md)。217 个作者提交身份从未等同于当日公开；LLM4LLM、MemGuard、Training Needs Trustworthy Worlds、Repo2Skill-Evo 的 arXiv 公告归属仍为 08-25。

08-22 自然日补查新增 **1 个材料家族**，不是原始命中数。Qwen Code 同日 nightly 与稳定版将选中的镜像绑定到拉取所得的内容摘要，使后续使用者拿到确定的镜像身份；版本 tag 不能充当执行身份，digest 也不能替代来源验证。已做安全变更的定点深入审阅，Books 已有覆盖、无修改。arXiv 无常规周六公告，日期限定登记查询也为零；另有范围外稿件及未恢复的官方目录，不能据此宣称全部来源无遗漏。补查已通过独立终审。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)与[官方 RSS](https://openai.com/news/rss.xml)按原发布时间跨过 08-20／24，自然日无条目 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)可见发布日期与[平台变更日志](https://platform.claude.com/docs/en/release-notes/overview) 08-20／26 的日界；主线定点补检 | 受阻 | 未恢复 Research 的当日历史完整目录，不能记为零 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml)和 [Google Research RSS](https://research.google/blog/rss/)各 100 项，覆盖自然日；Research RSS 有 1 条科学应用日期信号，范围外；另查两站 Publications | 受阻 | RSS 已处理，未恢复两站逐日论文目录 |
| SRC-META-AI | [官方论文结果](https://ai.meta.com/results/?content_types%5B0%5D=publication)、Global Search、[8 月 Newsroom](https://about.fb.com/news/2026/08/) 08-19／24 近界与官方域主线补检 | 受阻 | 论文结果与旧年份交错，未取得当日历史目录 |
| SRC-QWEN | [百炼官方模型变更](https://docs.bailian.console.aliyun.com/en/model-studio/newly-released-models)近界与作者原始制品；[Qwen Code 版本记录](../_sources/daily-20260823/SUPPLEMENT_20261121.md#qwen-code-版本归属与受限采用命题) nightly 与稳定发行同 08-22，1 家族 | 已检查 | 无 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/)和[更新日志](https://api-docs.deepseek.com/updates/)核 Vision Exp API（08-21）及作者模型制品（08-31），事件分别窗外 | 已检查 | 无 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[Kimi Code 日志](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html) 08-20／27 近界，官方 npm 未见当日版本 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 官方动态 Research 按明确停止保留；未复访或替代绕行 | 受阻 | 未取得 08-22 “全部”列表及原日期，不计零 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)时间排序首屏跨 08-14／26；官方版本说明核 08-26 Flash 窗外 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Blog](https://seed.bytedance.com/en/research)与[论文目录](https://seed.bytedance.com/en/public_papers)首屏 1–20/278，08-18／26 越过目标日，检查至 08-06 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [官方 Research](https://ernie.baidu.com/research/)及 ERNIE 官方 release，当前可见出版条目跨 05-09／11-05，无当日具名发布 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [官方 Paper](https://mimo.xiaomi.com/)和 [MiMo-Code 发行索引](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom) 08-19／09-23 近界，作者组织制品与官方域定点线索 | 已检查 | 无 |
| SRC-MINIMAX | [中英文 Research](https://www.minimax.io/blog)、Agent Tech Blog 与官方 News 08-13／26 近界、具名制品检查 | 已检查 | 无 |
| SRC-ARXIV | [官方 12 类日期页、时程、登记对照及 4 项具名边界](../_sources/daily-20260823/SUPPLEMENT_20261121.md#arxiv日期限定的查漏与定点排除)；日期页无新投、cross-list、replacement，登记目标 0、相邻工作日 1,142。未见具名当日修订 | 已检查 | 无 |

见[补查底稿](../_sources/daily-20260823/SUPPLEMENT_20261121.md)中的原日期、查询与停止点。未触发其他按需来源；没有扫描周源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code v0.22.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0) | 2026-08-22 | 镜像版本选择与执行对象分离：拉取镜像后，将后续使用绑定到仓库及本次拉取的 digest；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 Supply-chain Integrity](../../../../books/part-06-ai-infrastructure/72-security.md#supply-chain-integrity) |

## 4. 证据与知识整合

### [Qwen Code v0.22.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0)

稳定版与同日 nightly 同属一个家族；先前已公开的 PR 不是补充窗的首次技术披露，本次记录的是明确可取得的发行事件。固定版 `1c3a385d9bc83e0b2a1ce5a24454ce1d090595fb` 的 [resolver](https://github.com/QwenLM/qwen-code/blob/1c3a385d9bc83e0b2a1ce5a24454ce1d090595fb/.github/scripts/resolve-sandbox-image.mjs#L211-L318)把本次拉取所报的摘要与完整仓库限定匹配，无法确认就拒绝导出，不回退到可变 tag；即便先选择另一版本尝试拉取，仍要走同一绑定。受验[调用点](https://github.com/QwenLM/qwen-code/blob/1c3a385d9bc83e0b2a1ce5a24454ce1d090595fb/.github/workflows/qwen-autofix.yml#L1149-L1153)使用该输出。[源码内测试](https://github.com/QwenLM/qwen-code/blob/1c3a385d9bc83e0b2a1ce5a24454ce1d090595fb/.github/scripts/resolve-sandbox-image.test.mjs#L142-L257)覆盖匹配与拒绝情形；本次只核固定代码和测试定义，未运行 Docker 或 CI。验证失败会降低可用性；镜像内容身份不是签名、来源政策或全运行链安全证明。

同一发行的[有限 HITL 恢复设计](https://github.com/QwenLM/qwen-code/blob/1c3a385d9bc83e0b2a1ce5a24454ce1d090595fb/docs/design/daemon-ask-user-question-restore.md)默认关闭，只在符合条件的未回答人工询问上重新发出新请求，而不是恢复旧许可，不另计家族。Ch72 已把执行对象接回已审资产及装载前的 digest / attestation 约束；[Ch81 Human-in-the-Loop](../../../../books/part-07-agent/81-workflow.md#human-in-the-loop)已区分待人工处理的 workflow state 与实质授权。本次是以上原则的具体发行例证，不新增书稿段落。

## 5. 缺口与下一步

- 外部保留项：腾讯混元动态 Research 未取得 08-22 列表；维持停止。只有平台恢复并允许访问该日期的官方“全部”列表，或用户提供带日期的官方列表原件时，才定点重开该行，不探测或绕行。本窗终态保留项均不用于候选、Books 或无遗漏断言。
- 外部保留项：Anthropic Research、Google 两支 Publications、Meta FAIR 只取得可读目录、日期近界和限定主题查漏，未取得逐日历史记录。仅在得到官方当日快照、日期限定目录或具名作者原始正文及公开日期时，重开相应单行；不支撑零命中、候选、Books 或覆盖断言。
- 窗外：四个旧 arXiv 样本仍归 08-25，本日不再审；DeepSeek API 08-21 和后续开源制品 08-31 分开，不回填 08-22。当前无尚可执行的当日待办。

## 6. 复核

复核者：`/root`（独立于补查作者 `/root/aug23_author`）
结论：通过

独立核对 1/1 新候选、两种实际发行时钟、较早 PR 与同日 nightly 的身份；实读固定版 resolver、源码测试和工作流的实际消费点。核 Ch72 将身份、证明与授权分别约束，Ch81 的待答恢复也未授权新动作，因此沿用既有覆盖。用官方 cs.LG 周六日期页无三类公告小节、周一阳性日页以及登记对照校准周末边界；四个旧 arXiv 样本和领域应用不扩入本日，动态官方目录限制未记为零。补查前原稿与 Git 索引原文逐字匹配，V3 和 `git diff --check` 通过；[原滚动窗口独立复核](../_sources/daily-20260823/baseline-before-supplement-20261121.md#6-复核)不代替本次。
