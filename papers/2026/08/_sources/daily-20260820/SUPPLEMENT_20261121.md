# 2026-08-20 Daily：08-19 自然日增量来源与筛选

## 边界与原稿保护

- 补窗只认北京时间 2026-08-19，即 UTC `[2026-08-18T16:00:00Z, 2026-08-19T16:00:00Z)`。执行始于 2026-11-21 20:00 BJT。原 README 的 SHA-256 为 `106fbb3fd644ccabeac3ddc81747dbb9da6a910acf5ba9b2e2e581cad572acc6`；旧滚动窗口、21 条候选完整表行和 §4 原证据不改。本日前 [08-19 原日报](../../19/README.md) 的 18 个 exact-v1 只用于去重，不继承其旧准入或移动日期。
- 本次用现行主题切片；没有扫描每周来源。未访问腾讯混元动态 Research，不用其它入口绕过停止。研究限模型与 Infra 主线；科学应用不展开，安全只看防御义务和聚合评价，不收录可复现攻击的材料。

## 实际发现范围与停止位置

| 来源 | 来源、搜索边界与结果 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 和 [官方 RSS](https://openai.com/news/rss.xml) 的 1,421 个条目，按 `pubDate` 转 BJT。目标日实际三项：03:00 oversight（外部治理/教育合作，没改模型安全执行合同），06:00 Ads（市场扩展），15:00 Replit（客户采用）。[ZDR 预览](https://openai.com/index/offering-zero-data-retention-for-frontier-models/)网页写 Aug 19，官方 RSS 为 `Wed, 19 Aug 2026 19:00:00 GMT`，即 08-20 03:00 BJT；原公告与 09-22 rollout 更新分别是不同事件，不纳本自然日。搜索发现的 [system-card 更正](https://deploymentsafety.openai.com/gpt-5-6/change-log)涉及暂缓科学评估中 pass@1/pass@4 混报；记录指标身份纠错，未扩读领域方法，不作为本次系统结果。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[可见历史视图](https://www.anthropic.com/research?hsLang=en)及官网限定 `"August 19, 2026" after:2026-08-18 before:2026-08-21 research coding agent training`；独立的 [Platform 当日发布日志](https://platform.claude.com/docs/en/release-notes/overview#august-19-2026)直接证实 Computer Use 新版、Files/Skills GA 的兼容性和受管 Web 工具域限制。08-18 的 workspace response identity 和 08-27 的 SDK 返回形态修订均与当日组分开。Research 动态结果未恢复成逐日可审核历史截面。 |
| SRC-GOOGLE-AI | [DeepMind 新闻第 2 页](https://deepmind.google/blog/page/2/)的 August 2026 组，检查近界 Gemini 3.7 Flash（08-13）/游戏研究（08-21），[Research Publications](https://research.google/pubs/)作主题定点发现；[Google Research RSS](https://research.google/blog/rss/)近界 08-17/08-21，目标日无 RSS 项。公开日期只到月的目录不等逐日论文全集。 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication) / [AI Blog](https://ai.meta.com/blog/) 公开切片及 site 限时主题查询；列表混排不能用首尾日期宣称全部覆盖。稳定位点为 [Meta 作者仓 MoE-ViE](https://github.com/facebookresearch/moe_vie) 与 arXiv v1 同一家族，仅核正文日期，后续 conference / code 不能再次计数。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/) → [英文新目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 与 [Qwen Code npm 登记](https://registry.npmjs.org/%40qwen-code%2Fqwen-code)。目标 UTC 窗 3 个制品：0.21.14-preview.0 `00:51:00.335Z`、0.21.11-nightly.20260819.d87b272aec `02:41:29.957Z`、[v0.21.14](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.14) `02:45:12.309Z`。0.21.14 的 session live-state/catalogue version #9261 在 08-18 nightly 已公开，不把 stable 推广重复算新机制。#9184 certifying model 是相关身份修复；仅发布说明支持其在稳定制品中存在，若未来能证明本窗首次独立发布，再重开，不把同日预览拆成候选。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 与 [官方 API 更新](https://api-docs.deepseek.com/updates/)，跨 08-13 V4 Pro GA 与 08-21 Vision Exp；未见本窗机制公告。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)可见至 2025-11；[研究博客](https://www.kimi.com/blog/)及 [Kimi Code 0.37.2](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html#_0-37-2-2026-08-19)，按 0.37.0/.1（08-18）→0.37.2（08-19）→0.38.0（08-20）停止。同日 0.37.2 可核的是侧栏开关与泛称内部改善，不是状态语义变化；[百炼上架 Kimi K3](https://help.aliyun.com/en/model-studio/newly-released-models)是供应渠道，不是月之暗面新架构或正文。 |
| SRC-TENCENT-HUNYUAN | 动态 Research“全部”按已生效停止，不访问、不用镜像、站外制品或自动化绕行；原稿的旧覆盖只留历史，不把新窗记零。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 08-14 GLM-5.3→08-26 GLM-5.3-Flash，[官方发布说明](https://docs.z.ai/release-notes/new-released)可见 08-18/08-26。没有确认 08-19 独立新合约，不以产品索引换日。 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers) 1–20/278，08-26→08-18 Chain-of-Experience→08-12，目录无 08-19；[独立 Blog](https://seed.bytedance.com/en/blog)无可读历史截面。CoE 的作者条目和 arXiv v1 是一家族，见下方日期缺口；不读 08-26 暂缓科学条目方法。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)指向 [Research All](https://ernie.baidu.com/research/)；可见的近界机制项为 05-09、11-05，[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)可见旧代制品，无具名 08-19 变更。 |
| SRC-XIAOMI-MIMO | [MiMo Paper/Blog](https://mimo.xiaomi.com/)可见精选研究，[MiMo-Code Releases](https://github.com/XiaomiMiMo/MiMo-Code/releases)可见版本；限日期/主题搜索无具名 08-19 机制；精选页不是 08-19 的完整历史目录。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog) / [中文技术博客](https://www.minimax.cn/blog)可见 07-31 H3、08-13 Music 3.0 后跨至 10 月；[Agent Tech Blog](https://code.minimax.io/docs/techblog)可见最早条目 09-19。目标日 Agent Blog 原始切片未恢复。 |
| 表外：[Cursor](https://cursor.com/changelog/08-19-26) | 与本项目同窗的具名 Agent 生命周期发布触发，仅核官方当日 changelog，由官方日期栏定为 08-19；发布页只证公开功能，不以网页中的机械午夜字段声称实际时刻，不重扫厂商。 |

## arXiv 主题切片、先后界与处置

1. 主接口 `https://export.arxiv.org/api/query`，发现条件 `submittedDate:[202608171800 TO 202608181759]`（不是公开日期），按下表的分类与 `ti:"…"` 主题组，start=0、max_results=100 首屏六组均返回 429，未把失败读作零。公开月表定点补检 [CL 901–925](https://arxiv.org/list/cs.CL/2026-08?show=25&skip=900)已在 08-20 批身份；CL 951–975、976–1000、LG skip=1000、RO skip=180 的页面未成功恢复，不继续扩大分页；月表不证明公开日。
2. 使用 [DataCite DOI 官方接口](https://api.datacite.org/dois) 有界补线索：`client-id=arxiv.content`、`query=registered:[2026-08-18T16:00:00Z TO 2026-08-19T15:59:59.999Z] AND (titles.title:"TERM1" OR …)`，`page[size]=100&page[number]=1`；各组均仅一页即到末。由登记切片找标题、主题和正文，不将整个当天登记集变成逐项队列。

| 组 | 分类范围（初始 arXiv 查询） | 实际主题 | DataCite 命中 |
| --- | --- | --- | ---: |
| 模型 | CL/LG/AI | language model, foundation model, transformer, mixture-of-experts（arXiv 用 MoE）, long context, linear attention, diffusion language model, model compression；替代时补 tokenization | 18 |
| 训练 | CL/LG/DC/AI | pretraining, post-training, GRPO, distillation, training data, rollout, fine-tuning, distributed training；替代时补 optimizer | 13 |
| 推理 | DC/AR/OS/PF/PL/LG/CL | KV cache, speculative decoding, inference serving, GPU kernel, expert parallel, disaggregated inference, GPU scheduling, quantization, inference compiler, collective communication | 3 |
| Agent | AI/CL/MA/IR/LG | agentic, LLM agent, multi-agent, agent memory, tool use, tool calling, retrieval-augmented, model context protocol, agent harness | 32 |
| 评价 | AI/CL/LG/MA | LLM evaluation, agent evaluation, agent benchmark, reasoning benchmark, LLM judge, evaluation protocol, test-time scaling | 3 |
| 多模态 | CV/RO/LG/AI | world model, vision-language-action, VLA, multimodal foundation, multimodal large language, video generation, action-conditioned | 14 |

3. 六个组为 83 条匹配、去重 77 个身份，包含范围外和既审事件，不是当天论文总量；DataCite 的摘要可能反映新版，主张以 exact-v1 原件为准。上述 77 个身份里有 8 个与 08-19 原稿重合：16891、16947、17148、17289、17442、17528、17616、17756；原稿其余 10 个同样保留去重资格，不记成“这次查到”。对标题含糊和可能踩入模型/Infra 的读题摘；按材料级增量定点补证据，不按分类枚举，未承诺找齐无题关键词或未登记修订。没有发现注册表按需源的具名新发布批次；Seed 的 OpenReview 是具体家族日期恢复，不扫描 OpenReview 会议。
4. 下表按精确 DOI `10.48550/arxiv.2608.NNNNN` [原件端点](https://api.datacite.org/dois/10.48550/arxiv.2608.17423)提取 `relationships.client.data.id=arxiv.content`、`state=findable`、`publisher=arXiv`、唯一 `Submitted/v1` 和 `registered`。[arXiv 公告及发号规则](https://info.arxiv.org/help/availability.html)说明最终 ID/DOI 在公告分配，纽约 08-17 14:00～08-18 14:00 EDT 提交的最早常规公告是 08-18 20:00 EDT，即 08-19 08:00 BJT；[DataCite 登记定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)只给最晚界而非公告时刻。以下 20 篇的区间整体在同一 BJT 日；不把 `created`、月字段、提交或登记时间当官方公告时刻。若有具体较早公开正文，仍以首次公开为准。

| ID（v1） | Submitted UTC | registered UTC |
| --- | --- | --- |
| 2608.17071 | 2026-08-17T19:21:23Z | 2026-08-19T01:55:55Z |
| 2608.17188 | 2026-08-17T22:56:50Z | 2026-08-19T01:58:41Z |
| 2608.17234 | 2026-08-18T00:45:29Z | 2026-08-19T01:59:51Z |
| 2608.17253 | 2026-08-18T01:16:02Z | 2026-08-19T02:00:22Z |
| 2608.17310 | 2026-08-18T03:03:53Z | 2026-08-19T02:01:54Z |
| 2608.17325 | 2026-08-18T03:34:56Z | 2026-08-19T02:02:20Z |
| 2608.17379 | 2026-08-18T05:14:41Z | 2026-08-19T02:03:52Z |
| 2608.17402 | 2026-08-18T05:58:40Z | 2026-08-19T02:04:31Z |
| 2608.17411 | 2026-08-18T06:22:55Z | 2026-08-19T02:04:46Z |
| 2608.17423 | 2026-08-18T06:44:16Z | 2026-08-19T02:05:07Z |
| 2608.17587 | 2026-08-18T09:52:48Z | 2026-08-19T02:09:07Z |
| 2608.17597 | 2026-08-18T10:03:58Z | 2026-08-19T02:09:21Z |
| 2608.17600 | 2026-08-18T10:07:17Z | 2026-08-19T02:09:25Z |
| 2608.17695 | 2026-08-18T12:12:21Z | 2026-08-19T02:11:33Z |
| 2608.17707 | 2026-08-18T12:29:56Z | 2026-08-19T02:11:49Z |
| 2608.17713 | 2026-08-18T12:39:21Z | 2026-08-19T02:11:57Z |
| 2608.17804 | 2026-08-18T14:04:29Z | 2026-08-19T02:14:02Z |
| 2608.17941 | 2026-08-18T16:01:00Z | 2026-08-19T02:17:10Z |
| 2608.17994 | 2026-08-18T16:42:02Z | 2026-08-19T02:18:22Z |
| 2608.18025 | 2026-08-18T17:20:12Z | 2026-08-19T02:19:05Z |

### 独立终审的有界查漏

同 DataCite 时间、client 和标题 OR 条件，`page[size]=100`，三组都只取第 1 页即到末尾：系统组 `prefill,batching,KV,scheduling,router,accelerator` 9 匹配；评价组 `scoring,measurement,robustness,judge,grounding,correctness` 15 匹配；训练组 `credit assignment,advantage,knowledge distillation,policy optimization,activation,forgetting` 8 匹配。32 为三个查询的行数，与首批及组间可重叠，不把它们加成唯一论文数。16944/16953 再遇仍按原日期保留。追加定点核 17941/17994（均入选），另两项 17177、17711 题摘结束（同样核精确身份；提交/登记 UTC 分别为 08-17T22:36:12Z→08-19T01:58:23Z、08-18T12:34:09Z→08-19T02:11:54Z）。[17177](https://arxiv.org/abs/2608.17177v1) 是先写半形式规约再写通用测试的提示脚手架；对照能说明该流程局部差异，没有独立合约执行或新的评价硬边界，未展开实例。[17711](https://api.datacite.org/dois/10.48550/arxiv.2608.17711) 研究静态/时序扰动对经典图像分类 cascade 的置信分流；没有 LLM/多模态基础模型或其推理控制实证，不用类比扩项目边界。

### 题摘筛选与窄保留

- 日期保留，不用标题倒推公告：[16944](https://arxiv.org/abs/2608.16944v1) 2026-08-14T04:23:35Z → 注册 08-19T01:53:02Z，确定性、非抢占 KV 约束下将下界收紧到线性；[16953](https://arxiv.org/abs/2608.16953v1) 08-16T08:33:37Z → 08-19T01:53:15Z，局部硬件/仿真及 tolerance contract；[16926](https://arxiv.org/abs/2608.16926v1)/[16927](https://arxiv.org/abs/2608.16927v1) 分别 08-05T04:32:17Z / 04:40:26Z，注册 08-19T01:52:38Z / 01:52:40Z，目标模型反馈选样与粗细两级覆盖。最早常规日期均早于 08-19，窗口跨日；没有恢复可验证的具名 08-19 官方公告，非零命中但不列候选。仅在官方公告、作者首发正文或适用的同日精确证据到达时重开具名项。
- CoE [arXiv](https://arxiv.org/abs/2608.18027v1)、[Seed 条目](https://seed.bytedance.com/en/public_papers)与匿名 OpenReview 早稿为单一家族；Seed 作者目录的 08-18 日签已交给 [08-19 日报来源](../daily-20260819/DISCOVERY_20261121.md)定位。本窗只保留未证的 arXiv 同家族/实质修订线索；`X2WCbYA1ah` 的 OpenReview public notes 返回 403，停止，不以 PDF 索引月份认首发或另开材料请求。只有证实新版本改变了原有命题且公开事件落窗才重开。
- 已判范围外不追日期：16925/17162/17270/17504 是暂缓科学领域问题；17075/17521/17607/17872/18072 为医学任务；17544/17769 是 RF/电磁领域预测；16955/17739 是行业控制专用；16908/16928/17170/17172/17237/17328/17342/17536/17933/17966/18033/18058 的主贡献为具体任务或无模型/Infra 可迁移对照。17092/16921/17275/17665 不追攻击资料；题摘未见本项目可采用的新防御控制或窄实证边界。
- 相关但不直接入选的代表：17084 为综述，给出决策框架但没有新对照；17195 发布已有表示的可视化工具，未提出不同的 trace 信任或因果边界；17426 增题型和 VLM 打分维度，但无干预证明其测量修正；17895 增双语材料和检测器比较，未见新可比性控制；17950 为特定稀疏化观看 hidden 邻近性，题摘的几何相关不能认作 attention、因果可达或通用 hallucination oracle；17834 小样本案例支持可用性，不替代可恢复状态和权限验证。17453/17496 的题摘保留为边界对照：前者是单台物理试验组合、后者是 sim 的 proposal/ranking/shield 已有职责拆分，未取通用部署兼容或安全保证。17975/18034 是特定产物工作流，未将规划/工具/修订套用的整机对照拆成具体新机制。未入选对象不为题目相似启动全文或全面版本比对。
- 17071 的 v1 标的是 07-30 榜单快照，DataCite/新版摘要提到 08-20 快照；榜单时间不是同题论文日期。保 v1 受限实验，不把新版快照当旧证据。17379 的当前版本标题与 v1 有差异，仍用 v1 §2/4/7 的主张；提交版本变号未证明补窗内又有重要事件。
- 外部覆盖保留：arXiv 主题查询限流及部分官方日期档切片缺失、腾讯混元动态目录遵守停止、Anthropic/Google/Meta 与 Seed 独立 Blog、MiMo、MiniMax Agent Blog 未恢复的历史截面。这里只确认已命名入口和限定查询，不承诺无遗漏，不以缺口证明没有相关论文，不从这些缺口抽取性能/安全承诺。

## 独立终审

- `/root` 实际核对保存稿：原 21 条与原 §4 完整保留，20 个新增 exact-v1 日期联合界均可复算，与上一日报已审版本不重计。限定重放系统/评价/训练三组查询发现 17941/17994，确认 17177/17711 不足以形成具体主线增量；不扩扫其他类。
- 重核 17994 固定阈值的逐对置信界与同校准集择阈的证据差异，保持作者表 13 的覆盖代价，不外推未知流量的风险保证。确认 Claude 发布变更只限官方日期与公开合约，Cursor 功能供给不证明投递或凭据隔离；Qwen 先有的机制不重计。近日期精确版本及目录缺口单列。
- 独立读取 Ch66 的实际段落、相邻论证与审阅记录：同一合法等优集合才比较非零符号，公开 quick-start 的总体和去掉工具错误的不同调用子集不混分母；不将诊断视作合法更新方向或最终策略收益。其余写入的归属保原样。
