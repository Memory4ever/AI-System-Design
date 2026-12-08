# W15：七份 Daily 的窗口、独立复核和停点

周日 2025-04-13 汇编；北京时间来源窗 `2025-04-06 ～ 2025-04-12`，即 UTC `[2025-04-05T16:00:00Z, 2025-04-12T16:00:00Z)`。逐份读取标题、实际窗口、状态、§2/§5/§6 和具名 §4，七份 §6 都是非作者通过；逐份运行 `python3 -B scripts/validate_research.py --report …` 均通过。标准校验只证结构；正文、Books 及独立结论保持原粒度，不重新扫描日源。

| 北京来源日 | 已验收回执 | 可复查来源与证据 | 本周复用边界 |
| --- | --- | --- | --- |
| 04-06 | [04-07 §6](../../../04/07/README.md#6-复核) | [来源](../../../04/_sources/daily-20250407/SOURCES.md) · [证据](../../../04/_sources/daily-20250407/EVIDENCE.md) · [独立](../../../04/_sources/daily-20250407/INDEPENDENT.md) | Llama 4 本体已有覆盖，vLLM 0.8.3 与 Transformers 4.51.0 的已审差额、Ch14/Ch45 POST 复用；无常规周日 arXiv 公告。 |
| 04-07 | [04-08 §6](../../../04/08/README.md#6-复核) | [来源](../../../04/_sources/daily-20250408/SOURCES.md) · [证据](../../../04/_sources/daily-20250408/EVIDENCE.md) · [独立](../../../04/_sources/daily-20250408/INDEPENDENT.md) | SGLang 0.4.5 及相对 post4 的局部块/ROCm 修复已审；其比较证明 post4 已含代码，不证明 post4 相对 post3 的首次发行增量。独立 DeepEP 补丁日期未定。 |
| 04-08 | [04-09 §6](../../../04/09/README.md#6-复核) | [来源](../../../04/_sources/daily-20250409/SOURCES.md) · [发现](../../../04/_sources/daily-20250409/DISCOVERY.md) · [独立](../../../04/_sources/daily-20250409/INDEPENDENT.md) | New #130 的早稿可见性需独立原件；Llama 4 同体不再报，作者卡日期勘误不另立。 |
| 04-09 | [04-10 §6](../../../04/10/README.md#6-复核) | [来源](../../../04/_sources/daily-20250410/SOURCES.md) · [证据](../../../04/_sources/daily-20250410/EVIDENCE.md) · [独立](../../../04/_sources/daily-20250410/INDEPENDENT.md) | A2A 协议、ADK SDK、Ironwood 已分别审；Hogwild Ch44、NTP Ch37 各自写后通过。MTAD 只保留未确版的独立制品事件。 |
| 04-10 | [04-11 §6](../../../04/11/README.md#6-复核) | [来源](../../../04/_sources/daily-20250411/SOURCES.md) · [证据](../../../04/_sources/daily-20250411/EVIDENCE.md) · [独立](../../../04/_sources/daily-20250411/INDEPENDENT.md) | A2A Cloud Next 集成稿不是第二次协议变化；FuseMoE 无确切当窗新代码制品。 |
| 04-11 | [04-12 §6](../../../04/12/README.md#6-复核) | [来源](../../../04/_sources/daily-20250412/SOURCES.md) · [证据](../../../04/_sources/daily-20250412/EVIDENCE.md) · [独立](../../../04/_sources/daily-20250412/INDEPENDENT.md) | 复用 Ch17 非作者检查；REBEL 早期正文可见性受阻，两篇撤回与已证早发不是待办候选。 |
| 04-12 | [04-13 §6](../../../04/13/README.md#6-复核) | [来源](../../../04/_sources/daily-20250413/SOURCES.md) · [发现](../../../04/_sources/daily-20250413/DISCOVERY.md) · [独立](../../../04/_sources/daily-20250413/INDEPENDENT.md) | 非常规周六公告日；Cloud Next 回顾仍与原 A2A 协议同核，未发现新版本。 |

## 旧周稿隔离与点名作品

`git show 2040758:papers/2025/weekly/2025-W15/README.md` 的 blob `bfabe1739f2650f9c460cb36221723710aaa30fc` 明写旧窗口 `04-07～04-13`，及旧评分、41 个 owner、Historical Books Frozen。只取具名查漏提示，不继承日期、分数或覆盖/Books 结论；不将旧稿列出的 W16 回拨条目自动批量收回，也不创建 Daily。特别是旧稿 `vLLM 0.8.4` 仍窗外，并不能代替本周已审的 `0.8.3`。

- **Llama 4 模型本体：** [04-07 作者证据](../../../04/_sources/daily-20250407/EVIDENCE.md)已绑定北京时间 **04-06 03:18:56.322** 的 Meta 发布、[历史英文原文](https://web.archive.org/web/20250405185132id_/https://ai.meta.com/blog/llama-4-multimodal-intelligence/) 和固定 `5fdf831`。Scout 与 Maverick 同发，比较激活/驻留、块内可见性与部署边界；修正卡片日期的 `1ba7d45` 非同模型的另一首发。框架 release 是各自代码事件：vLLM 0.8.3、Transformers 4.51.0、SGLang 0.4.5 只复用各 Daily 审阅；后续框架 bug fix 若有独立语义差额，不再为模型架构打第二次分。
- **A2A 原协议：** [04-10 证据](../../../04/_sources/daily-20250410/EVIDENCE.md)已绑定 [当日固定初始规范树 `69a24017d4963b738f426359b69e80c5f5ea9c7d`](https://github.com/a2aproject/A2A/tree/69a24017d4963b738f426359b69e80c5f5ea9c7d) 与官方首发，归北京 **04-09**。`sessionId`、调用方 task ID、订阅和状态/产物的分离已审，承载于 Ch83 已有责任边界；不把后版 schema、当期其他 Google 工具、[04-11](../../../04/11/README.md#2-来源覆盖) 和 [04-13](../../../04/13/README.md#2-来源覆盖) 的首日回顾/集成重复或新算。旧稿尚无 cryptographic pin 的判断已由本轮 Daily 固定树取代。

## 日级保留项的恢复界限

- **历史目录：** Google Publications 日粒度、DeepMind 的缺片、Meta FAIR、Anthropic 历史分栏、DeepSeek Research、Kimi、Z.ai、Seed、ERNIE 与 MiniMax 的确切范围见上表各来源及 §5。同期可夹窗的官方目录、带标题/日期的有界 archive 或具名可读正文可恢复其中一行；不拿月档和当前站点阴性结果当零命中，不重跑整个日源组。
- **具名事件：** [DeepEP layout patch](../../../04/_sources/daily-20250408/SOURCES.md#deepep-具名事件的日期缺口) 只在同 SHA 的可定时公开原件到达时复查；SGLang 的适配版本不是 DeepEP 仓库补丁首发证据。[New #130](../../../04/_sources/daily-20250409/DISCOVERY.md#代表排除与具名回查) 缺带公开权限/日期的早稿或当窗实质增量。MTAD 需[当窗固定制品](../../../04/_sources/daily-20250410/OPENREVIEW.md)，论文不是新事件；FuseMoE 只有能证明当窗不同实现的固定树才恢复。REBEL 仅作者卡的日期与 v1 提交重合，须同期可公开核对的正文或实际发布档，OpenReview 访问限制不绕过。04-09 常规 arXiv 复用 CS 总榜和 CV 回放；未恢复其他单类别历史页面不另算覆盖。
- **用户暂停：** 混元及其不可隔离内容不访问，也不镜像；继承约定的其他暂停，不使用 arXiv Catchup。风险材料只保留可隔离的非操作性防御判断或排除，不复现。
