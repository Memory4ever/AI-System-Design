# 2026-09-16 Daily：增量来源与准入

执行日：2026-11-21（北京时间）。范围仅 2026-09-15 自然日；[原滚动窗及 63 行候选](./baseline-before-supplement-20261121.md)继续有效。读[本日发现记录](./DISCOVERY_20261121.md)的十二类同日入口与有限题名线索后，只核下面的语义相关项；相邻旧日报与本日旧表仅用于按 ID 去重。各分类的 New/Cross/Replacement 展示量不是候选数，不重跑宽列表、相邻日或 Weekly；没有具体重要修订信号的 Replacement 不展开。

## 期内 arXiv 入口与日期

按模型/后训练（sharding、OPD、student state）、Agent（trace、failure attribution）、检索（MoE retriever）、World Model（latent controller、state execution、physical fidelity、compute-value）检查具名条目。不从全部类别命中逐项关闭。补查停止在原始记录的 10 条完整 v1 摘要、各自 primary category 的同日 New 及实质差额的必要原文。六个同日 New 原件都在页首显示 **Tue, 15 Sep 2026**，分组完整可见；同一 ID 的 Cross 不重复计入，也不把交叉出现当第二次首次公开。按照[官方公告日程](https://info.arxiv.org/help/availability.html)，对应批次为北京时间 09-15；原始 v1 页的 `Submitted` 字段并不担当公开日。以下精确 DOI 的 DataCite `registered` 为附加日期证据，不当成官方首次公开时刻。

| 论文 | 官方同日 New | DataCite `registered`（UTC） | 准入判断 |
| --- | --- | --- | --- |
| [2609.13846v1](https://arxiv.org/abs/2609.13846v1) | [cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-15) | [03:46:16](https://api.datacite.org/dois/10.48550/arXiv.2609.13846) | 取消阻塞规约使下游先读不完整 residual；保持 DTP 设置时，FFN 布局也改变蒸馏恢复速度，不只是按设备均分参数。 |
| [2609.14193v1](https://arxiv.org/abs/2609.14193v1) | [cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-15) | [03:53:39](https://api.datacite.org/dois/10.48550/arXiv.2609.14193) | 重复同一个 prompt 仍可访问不同的学生状态；配平每步 rollout 数后，prompt 去重规模不是数学 OPD 的充分预算量。只审 v1；落窗后方有新版，不将新版证据倒灌。 |
| [2609.14636v1](https://arxiv.org/abs/2609.14636v1) | [cs.LG](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-15) | [04:03:05](https://api.datacite.org/dois/10.48550/arXiv.2609.14636) | 在线用 teacher 认可变化触发停止，再从有支持的弱轮次重采；对照固定长度、人工 curriculum 与仅停止，区分省算和后段覆盖。 |
| [2609.13463v1](https://arxiv.org/abs/2609.13463v1) | [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-15) | [03:38:03](https://api.datacite.org/dois/10.48550/arXiv.2609.13463) | 同初判后让诊断器专找尚未覆盖的证据，对比被动重审和独立采样；作用局限于可观测的长 trace，不是证明真实因果。后续 v2 不计入本窗。 |
| [2609.14833v1](https://arxiv.org/abs/2609.14833v1) | [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-15) | [04:07:39](https://api.datacite.org/dois/10.48550/arXiv.2609.14833) | 固定视频读出，区分同模型文字一致与独立模拟参考；正反指令能改变事件但未建立量值保真。不是仅增加 benchmark。 |
| [2609.15801v1](https://arxiv.org/abs/2609.15801v1) | [cs.AI](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-15) | [04:31:12](https://api.datacite.org/dois/10.48550/arXiv.2609.15801) | 相同事件预测和条件方差也可能要求相反的损失最优更新；对持有当前状态作固定损失对照与独立分组校准。 |
| [2609.13257v1](https://arxiv.org/abs/2609.13257v1) | [cs.CV](https://arxiv.org/catchup?subject=cs.CV&date=2026-09-15) | [03:33:36](https://api.datacite.org/dois/10.48550/arXiv.2609.13257) | v1 页 09-06 提交但 09-15 在 New；针对同名早发线索未见具名更早完整公开稿，原文重用旧 PAI readout 不等本文已早发。采样的 oracle 上界能升、固定可用选择器的兑现可不升，必要成本分账。 |
| [2609.13845v1](https://arxiv.org/abs/2609.13845v1) | [cs.RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-09-15) | [03:46:15](https://api.datacite.org/dois/10.48550/arXiv.2609.13845) | 固定 terminal loss 与频繁滚动重规划产生不断推迟到达；用示教偏移做训练到达索引、区别保持项的作用。 |
| [2609.14561v1](https://arxiv.org/abs/2609.14561v1) | [cs.RO](https://arxiv.org/catchup?subject=cs.RO&date=2026-09-15) | 未请求；New 已定日 | 排除：用 JEPA 式隐地图与 waypoint 组合，只报告一个 HM3D-ObjectNav 子集相对于复现导航基线的系统分数。完整摘要没有区分共享预测与地图/解码组合的作用，不能据此改变已有空间状态或动作接口选择；没有异常、纠错或实质修订信号，不扩全文。 |
| [2609.13486v1](https://arxiv.org/abs/2609.13486v1) | [cs.IR](https://arxiv.org/catchup?subject=cs.IR&date=2026-09-15) | [03:38:33](https://api.datacite.org/dois/10.48550/arXiv.2609.13486) | 不只是改 backbone；固定文档索引，改变 query expert count，配对 nDCG 与编码代价，确定何时可独立改变读路径。 |

按上述 exact v1 身份与当前公开页可见标识轻核：未见窗口内撤回信号。仅有后来修订或普通 Cross，不为排除想象中的历史变化扩大请求。

## 机构入口和具名关闭

- OpenAI：使用[官方新闻 RSS](https://openai.com/news/rss.xml)的既有补查，1421 项日期定位后未见 09-15 命中；不把 RSS 断言扩大为站点全覆盖。
- Anthropic、Meta：定位 [Anthropic Research](https://www.anthropic.com/research)和 [Meta AI Research](https://ai.meta.com/research/) 的 09-15 前后标题，再按机构域名限 09-14 至 09-16 搜索模型、训练、Agent 与研究发布；没有确认需入池的 09-15 机制事件。经济情景条目是经济仿真应用，不应改判为 LLM 系统研究。
- Google：DeepMind 和 Google Research 的[两份 RSS](./DISCOVERY_20261121.md)各有 100 项，日期过滤未命中不能压掉官网。已查看 09-15 [Retrieve-for-Train](https://research.google/blog/bypassing-inference-bottlenecks-accelerating-complex-ai-search-with-retrieve-for-train/)和其[正式论文](https://proceedings.mlr.press/v306/jiang26aa.html)，其 exact v1 [R4T](https://arxiv.org/abs/2603.06397v1)已在 [2026-03-10 日报](../../../03/10/README.md)审阅归档；09-15 是对同机制的解读，不是正文修订、代码合同或独立新证明；保留旧关闭。
- Qwen：从[旧博客](https://qwenlm.github.io/)到[官方新博客](https://qwen.ai/blog)定位日期；新目录机器读出受限。定点核 [npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 的两个 codemode-responses dev 记录和同日 nightly。两个 dev 只确认各自分发（09-14T17:23:22.733Z、17:50:24.640Z），未找到作者对外变更合同，不把 tag 名包装成正式机制。保留 [夜间版本](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.4-nightly.20260914.f024b37689)，GitHub `relative-time` 09-14T22:02:19Z，npm 09-14T22:15:20.917Z，均落窗口；具体 [#11852 搜索预算](https://github.com/QwenLM/qwen-code/pull/11852)和 [#11864 Hook 兼容](https://github.com/QwenLM/qwen-code/pull/11864)可复查。[下一 preview](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.5-preview.0)的 GitHub 时标 09-16T08:54:15Z，不并入。本窗不因此扩扫 Qwen Code 全仓 PR。
- DeepSeek：复查[官方研究/产品列表](https://www.deepseek.com/)已列出 V4.1、V4、V3.2 等可见入口，配合限日的官方域名模型及系统主题检索；没有新增可坐实的 09-15 事件，不把主页最新卡片当历史索引。
- Moonshot：查 [Kimi Platform Blog](https://platform.kimi.com/blog)可见列表，定点 [Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) `0.43.1` 的 09-15T06:57:35.600Z，对比[作者版本说明](https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/release-notes/changelog.md#0431-2026-09-15)。作者[精确 tag](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai%2Fkimi-code@0.43.1)最早可见发布时标是 09-15T06:51:26Z，略早于同版 npm。仅按同版说明保留子任务中断/主进程及状态责任；不合并 `0.43.0`、`2.0.0` 或 clipboard 等零散变化。
- 腾讯混元：按已有平台停止，不访问动态 Research、不换路径或镜像。只保留这一隔离缺口，不能把旧窗无命中拿来证明补充窗。
- 智谱：检查[官方 Research](https://www.zhipuai.cn/zh/research)时间序可见最高项 08-26，再定点[发布说明](https://docs.z.ai/release-notes/new-released) 09-15，无新增确认事件。
- 字节 Seed：Research 入口抓取超时；同一官方[论文目录](https://seed.bytedance.com/en/public_papers)明确跨过 09-19、09-01，09-15 无该切片命中；域名日期检索不扩到 AI for Science 或整个作者列表。
- 百度 ERNIE、小米 MiMo、MiniMax：查[百度技术博客](https://ernie.baidu.com/blog/zh/)可见更新、[MiMo Paper/News](https://mimo.xiaomi.com/)日期榜与[MiniMax 英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)（可见 09-19、09-22 等），按 09-15 模型/训练/推理与 Agent 发布定点检索；没有确认新的在窗机制。可见站点不是各机构完整历史全集。

按需仅对具名产品发布的上面两个受影响面读确切官方说明/差异，不启动周频。抽检应覆盖 GLAM 的 component-mix 排除、Qwen 的 dev/nightly 差别、Google 同家族旧事及机构日期停点。
