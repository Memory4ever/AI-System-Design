# 2026-10-03 Daily：10-02 自然日增量的原始依据和停点

初步发现为 [11-21 记录](DISCOVERY_20261121.md)；本次 11-22 北京时间续核。本补查前一完整北京时间自然日，不重做原滚动窗。原入口 `SOURCES.md` / `ADMISSION.md` 的旧窗口与证据不改。这里附日期和筛选边界，不另代日报的候选、证据或验收。

## 公告分组与版本身份

实际请求 `https://arxiv.org/catchup?subject=<分组>&date=2026-10-02` 的 CL、LG、AI、CV、DC、RO、AR、PL、OS、PF、IR、MA 12 页。发现原始计数保留在初步发现记录；不是独立论文数或逐项筛选队列。按已有十个具名身份，加主题题名定位 `speculative decoding`、`KV cache pruning/reuse/compression/transfer`、`world model + planning/action/closed loop`、`on-policy distillation`、`inference scheduling/disaggregation`、`Agent + stateful/settlement/persistence/memory contract/authorization`、`prefill/decode`，对足以改变初判者打开完整题摘、版本及精确正文。去重以 arXiv stem/事件分组，不用当前版本的日期倒填。停止在这些主题查漏和具名修订，不把关键词当封闭筛选器或宣称全部标题与全文均已验收。

官方归属按 [公告排程](https://info.arxiv.org/help/availability.html) 与实际 Catchup 分组使用。该常规公告对应 10-01 20:00 EDT，即 10-02 08:00+08；它早于原滚动窗 09:00 但在自然日补窗内。以下 `registered` 只是 DataCite 字段，不替换真实公告时刻；分类页 New 的直接证据也不要求七月提交的稿子强行向七月归档。版本历史与明确早正文分别判。

| 公告身份 | 精确正文 | v1 提交 UTC（非公开） | 精确 DOI `registered` UTC（旁证） |
| --- | --- | --- | --- |
| [CL/New](https://arxiv.org/catchup?subject=cs.CL&date=2026-10-02) | [AgSpec](https://arxiv.org/html/2610.01108v1) | 10-01 05:48:29 | [10-02 02:58:28.000](https://api.datacite.org/dois/10.48550/arXiv.2610.01108) |
| [LG/New](https://arxiv.org/catchup?subject=cs.LG&date=2026-10-02) | [EchoPress](https://arxiv.org/html/2610.00412v1) | 09-30 14:04:50 | [10-02 02:43:17.000](https://api.datacite.org/dois/10.48550/arXiv.2610.00412) |
| LG/New | [JEPA-TTT](https://arxiv.org/html/2610.00722v1) | 09-30 21:13:59 | [10-02 02:50:02.000](https://api.datacite.org/dois/10.48550/arXiv.2610.00722) |
| LG/New | [CTWM](https://arxiv.org/html/2610.01373v1) | 10-01 09:42:42 | [10-02 03:04:23.000](https://api.datacite.org/dois/10.48550/arXiv.2610.01373) |
| LG/New | [MOPD](https://arxiv.org/html/2610.02179v1) | 10-01 17:57:44 | [10-02 03:24:31.000](https://api.datacite.org/dois/10.48550/arXiv.2610.02179) |
| [AI/New](https://arxiv.org/catchup?subject=cs.AI&date=2026-10-02) | [DRelay](https://arxiv.org/html/2610.01439v1) | 10-01 10:37:32 | [10-02 03:06:01.000](https://api.datacite.org/dois/10.48550/arXiv.2610.01439) |
| AI/New | [CausalCompose](https://arxiv.org/html/2610.00012v1) | 07-12 04:03:37 | [10-02 02:34:31.000](https://api.datacite.org/dois/10.48550/arXiv.2610.00012) |
| [CV/New](https://arxiv.org/catchup?subject=cs.CV&date=2026-10-02)；CL/LG/AI Cross 去重 | [LEGO-OPD](https://arxiv.org/html/2610.00333v1) | 09-29 13:57:51 | 不需要；官方 New 直接定日 |
| CV/New | [HAWK](https://arxiv.org/html/2610.00623v1) | 09-30 19:26:06 | 不需要；官方 New 直接定日 |

上述七个已读 DOI 的 `data.relationships.client.data.id=arxiv.content`、`state=findable`、URL 对应原 stem。AgSpec v2 提交 10-06、CausalCompose v2 提交 10-29，不拿后版结果回签；未见影响本项准入的早正文/撤回原件。直接公告在此优先于提交下界，本记录不声称七月提交到十月之间绝无其他私下或公开传播。

## 负侧与重复判据

- [2610.00280](https://arxiv.org/abs/2610.00280)：完整题摘谈带结构的物理系统模拟，用学习力学补已知方程；其目标是特定科学动力学的稳定性与反事实拟合，不把领域物理预测自动转为本项目的模型系统贡献。[2610.01048](https://arxiv.org/abs/2610.01048)：完整题摘以复杂网络为可模拟环境，为网络算法设计与特定拓扑上的策略性能服务；没有新的通用 Agent 或环境模型机制被证成。按研究范围关闭，不额外追查不改变结论的首发。
- [Kepler `2610.00834`](https://arxiv.org/abs/2610.00834v1)：可执行模型、retrodiction / conditional prediction、污染对照与轨迹成本是真问题，不以 benchmark 名称排除；但 [作者 2026-09-01 正文和链接的工件](https://www.wensenwu.com/thoughts/kepler) 已披露同一主机制、公开集结果、完整性事件及受限成本；本批 arXiv New 不移动首发，不对其早日启动复审，不复述绕防或污染复现。
- [VoiceChat `2609.21967v2`](https://arxiv.org/html/2609.21967v2)：CL/AI Replacement；v2 提交 `2026-10-01 04:04:51 UTC`。定点对比 [v1](https://arxiv.org/html/2609.21967v1) §2.2/评价/工具调用限制，主要名称改动，同类分数、等待响应与不可在该阶段用语音重定向生成没有新机制。[早日报证据](../../../09/_sources/daily-20260922/DISCOVERY_20261121.md) 已定点比 [NVIDIA 固定模型卡](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B/blob/fb0f94eaf4d03ddc430f39565229393fa1b50c26/README.md)，本日只关闭受影响修订。
- [Thinkingbox v4](https://arxiv.org/html/2608.19741v4)（CL Replacement，相邻 v3）与 [TAGGRAPH v2](https://arxiv.org/html/2609.38353v2)（AI/IR Replacement，相邻 v1）：核精确 HTML 的正文段落、表格文字与图注无机制/评价差额；不把新附件或页面字节变化自动当重要修订，不宣称二进制材料全等。Thinkingbox 初版已有 [08-21 原判断](../../../08/21/README.md)；TAGGRAPH 不因此声称旧 v1 已有本地采用。
- [OpenAI RSS](https://openai.com/news/rss.xml) 既有 1421 条切片的三个日期线索均读原核心：[Chatham](https://openai.com/index/chatham-financial/) 是交易校验应用与早期人工比较，[Albertsons](https://openai.com/index/albertsons-reimagining-retail/) 是选购/下单入口及企业推广（原页显示 Oct 1，RSS日期线索不能替代首发），[The eternal complement](https://openai.com/index/the-eternal-complement/) 是署名宏观随笔。没有公开可单独采用的模型、运行时或评价机制，不要求为清退精确还原时区。Google 同窗 RSS 的 TEE/FL 已由原 [ADMISSION](ADMISSION.md) 做过旧论文传播判定；无须重复读。Kimi Code npm 日期切片无匹配，范围限该包。混元补窗不复访、不换入口、不绕行；原滚动窗的有限读取不能供增量窗口使用。

## 重要修订的停止位置

| 公告分组 | 本窗版 / 归属 | 对比后只留下的差额 |
| --- | --- | --- |
| LG/Replacement | [LumoTree v2](https://arxiv.org/html/2609.23900v2)，`2026-10-01 01:53:32 UTC` 提交；[v1](https://arxiv.org/html/2609.23900v1) 为旧家族 | §III–V 把 emitted 与 materialized prefix、recurrent/conv/KV 发布合同分开；§VII 的算术校验与执行/采样仍分开。当前页明示 v3 纠错，v3 提交原值 `2026-10-04 21:37:43 UTC` 在窗外。仅核 [v3 §VII-F](https://arxiv.org/html/2609.23900v3) 的反证影响：处理 logits 时需走候选祖先而不是物理扁平行；v2 含 penalty 的部署/重放数字与分布主张不得采用，v3 复测也不代填本窗。未找到 v1 本地正式代表，不为修订补旧分。 |
| LG/Replacement | [EfficientRollout v2](https://arxiv.org/html/2606.18967v2)，v2 提交 09-30 23:16:38 UTC；[06-18 原家族](../../../06/18/README.md) | Table 2 含 quantized drafter 的 CPU 等待优化；新增三配对种子的整步与 rollout 结果；Table 7 同路径顺序增量用旧执行版本，不与 Table 2 混算。只核测量/归因边界，原派生草稿机制不重分。 |
| CL/LG Replacement，去重一项 | [TT-OPD v2](https://arxiv.org/html/2609.34447v2)，v2 提交 10-01 03:43:03 UTC；[09-30 原家族](../../../09/30/README.md) | §5 Table 4 八组训练总用时整体修正，最多约 6% 而非约 2%；不能以 O(k+1) 局部坐标数推系统总耗时。固定 prefix 期望梯度不受影响，原 Books 没有采纳 2%。 |
| RO/Replacement | [RoboActualizer v2](https://arxiv.org/html/2609.36413v2)，v2 提交 10-01 01:47:31 UTC；[10-01 原家族](../../01/README.md) | Eq.3 保留 realization 对语言条件，Eqs.6–7 说明 clean 目标与截断分母；RoboTwin 50 demonstrations 是每任务，附录中 LIBERO 的 4 次 Euler 去噪不是执行 10 个动作步；Table 2 分项更改而总体均值相同。旧报告冻结主干与联合预测结论仍成立，不反读 v3/v4。 |

## Qwen Code 发布：真实 delta 而非累计 changelog

[官方 release API](https://api.github.com/repos/QwenLM/qwen-code/releases/tags/v0.24.7-nightly.20261001.a7deb01bcb) `published_at=2026-10-01T22:01:32Z`（北京时间 10-02 06:01:32），`prerelease=true`；npm 原记录 `2026-10-01T22:18:18.108Z` 只是后续登记。对照 [上一 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20260930.57e720bc97) 与 [实际相邻提交](https://api.github.com/repos/QwenLM/qwen-code/compare/57e720bc97...a7deb01bcb) 的 23 个 delta commits，不拿 release body 跟稳定版比较的累计项目充当新入项。此前的 approval Action 与 provider unknown 已在 [10-02 增量](../../02/README.md) 处理，不把其设计重计。

从真实差额定点核 [#13109](https://github.com/QwenLM/qwen-code/pull/13109) detach/物理确认、[#13114](https://github.com/QwenLM/qwen-code/pull/13114) 原操作同一身份与独立限时验证、[#13037](https://github.com/QwenLM/qwen-code/pull/13037) 受控发布及读取、[#13115](https://github.com/QwenLM/qwen-code/pull/13115) claim 续约仍受 fence。另核 [#13110](https://github.com/QwenLM/qwen-code/pull/13110) 文件 before-image/冲突、[#13107](https://github.com/QwenLM/qwen-code/pull/13107) 已有 approval 的 UI 消费者、[#13020](https://github.com/QwenLM/qwen-code/pull/13020) 只将当前可审查 schema 用于调用、[#13083](https://github.com/QwenLM/qwen-code/pull/13083) 合格 checkpoint 的 Hosted Turn 恢复；[#13131](https://github.com/QwenLM/qwen-code/pull/13131) private ACP child 工件无生产 caller，不说已启用。普通测试、日志和展示变更以相邻提交题名定位后停止；[#13119](https://github.com/QwenLM/qwen-code/pull/13119) 只证该本地保存的 atomic replace，不重入同家族计数。只保公开支持的防御性合同、权限默认与测试边界，不记录绕过、复现或失效注入操作。
