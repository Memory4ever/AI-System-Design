# 2023-10-05 作者续跑：来源停点与后批校准

窗口为北京时间 2023-10-04，原始停点及首批收据见 [DISCOVERY](DISCOVERY.md)。不改旧候选日期；先核原件，再区分第一公开正文、后续版本和制品。

## 当日原榜恢复与 Replacement 限制

对首轮 TLS 失败的三个 `recent` 原件以 `curl -L --compressed` 重放，均取得 HTTP 200；仅消费页面 `Wed, 4 Oct 2023` 栏到下一日标题，不处理邻日条目：

| 原榜 | 目标日实际范围与筛选 |
| --- | --- |
| [cs.PL](https://web.archive.org/web/20231007143057id_/https://arxiv.org/list/cs.PL/recent) | 8 条，`item4–11`，到 Tue 10-03 `item12`。L2MAC 是 `item8`（Cross from cs.SE），精确 ID `2310.02003`，直接解决其组合日期跨日；`2310.01831` 的自然语言到形式规约是具名补查。Stencil-HMLS、Flang/MLIR 的目标是 stencil、Fortran 通用域而非 LLM kernel/编译；其余语言工具不属主线。 |
| [cs.PF](https://web.archive.org/web/20231007143022id_/https://arxiv.org/list/cs.PF/recent) | 4 条，`item4–7`，到 `item8`。一般队列、Markov monitoring、workers ranking 无模型 runtime 对象，Stencil-HMLS 与 cs.PL 重复。 |
| [cs.IR](https://web.archive.org/web/20231007142318id_/https://arxiv.org/list/cs.IR/recent) | 7 条，`item17–23`，到下一栏 `item24`（25 条页面上限发生在 10-03，未截本日）。首条 `2310.01612` 的冻结多层旁路已转确版证据；其余为同义词发现、推荐/危机、一般网络推断、场景应用，不是 RAG 索引或记忆。 |

另外以 Availability API 对 cs.CL/AI/LG/CV/DC/RO 的 `/list/<cat>/new`、`timestamp=20231004150000` 探同期入口：最近捕获依序是 10-09、10-10、10-09、09-25、08-09、12-23，不据其日期推目标公告；cs.CL 的 CDX 对 `arxiv.org/list/cs.CL/pastweek*` 10-04 至 10-10 未返回匹配 JSON 记录。未得到大类目标日完整原榜。另查 official Atom `(cat:cs.CL OR cat:cs.LG OR cat:cs.AI OR cat:cs.CV OR cat:cs.DC) AND lastUpdatedDate:[202310022000 TO 202310041559] AND (ti:Transformer OR abs:"language model" OR abs:"distributed training" OR abs:"GPU")`，lastUpdatedDate 降序，首 30/125 包含 2024/2025 的当前 version；命中只能作历史版本线索，不能替代 10-04 Replacement。缺大类和 cs.DC 尾段以及在范围 Replacement 的同日公告正文、同期分段镜像或可定位具体版本的原声明；缺段不记零。

## 日源机构的本窗切片

仅 Daily 注册表。原站历史界不是组织创立界；现站、项目 release 和题录各自只覆盖实际列出的内容。

| 来源 | 实际查阅与可复查结论 |
| --- | --- |
| OpenAI | 定点查官方研究、模型/system card 与同期发布；[DALL·E 3 system card](https://cdn.openai.com/papers/DALL_E_3_System_Card.pdf) 封面 10-03，[厂商回顾](https://openai.com/global-affairs/our-approach-to-frontier-risk/) 明说 10-03 公开，不改到本窗。首批 W&B 与状态公告的具体排除保留。未获得原 Research 列表完整日切片。 |
| Anthropic | 保留首批 Societal Impacts 阳性结果；[Interpretability](https://www.anthropic.com/research/team/interpretability) 尾有 10-05 dictionary learning 邻条，原页 Published Oct 5；[Alignment](https://www.anthropic.com/research/team/alignment)、[Engineering](https://www.anthropic.com/engineering)、[Frontier Red Team](https://www.anthropic.com/research/team/frontier-red-team) 的初始列表未回显 2023，不能据此说当日无条目。同期 [Alignment 论文列表](https://alignment.anthropic.com/) 只给部分 October 月份，不能精确归日。未恢复这些分页的 10-04 历史片。 |
| Google AI | DeepMind [Publications 第 9 页](https://deepmind.google/research/publications/page/9/) 实读 10-02 → 10-03 两条同家族→ 10-05 邻界；站内机构日历与同篇 arXiv 公告不是同一事件。Google Research 定点命中 [10-04 球面 CNN](https://research.google/blog/scalable-spherical-cnns-for-scientific-applications/)（归研究科学应用排除），产品博客 Assistant with Bard 已排除；尚无 Pubs 同期历史完整主题页。 |
| Meta / FAIR | [官方 Research](https://ai.meta.com/research/) 目标窗主题查漏并实际对读 [Connect 的 Llama 更新](https://ai.meta.com/blog/llama-2-updates-connect-2023/) 与 [FAIR 年度回顾](https://ai.meta.com/blog/fair-10-year-anniversary-open-science-meta/)；[生成图像 system card](https://ai.meta.com/tools/system-cards/ai-systems-that-generate-images/) 标 09-27，11-30 回顾不能转成本日事件。缺完整 FAIR 历史日切片。 |
| Qwen | [原项目 NEWS](https://github.com/QwenLM/Qwen#news) 明列 09-25 Qwen-14B、qwen.cpp、Qwen-Agent，下一条 10-17 Int8；[Qwen 技术报告](https://arxiv.org/abs/2309.16609v1) v1 在 9 月提交，与本日无已知修订。主项目这段已查，今博客首屏重定向且只显示近稿，不能代替 2023 年 Qwen-VL 与技术博客日切片。 |
| DeepSeek | [DeepSeek GitHub 组织元数据](https://api.github.com/orgs/deepseek-ai) `created_at=2023-10-18T09:17:52Z`，该组织项目入口当日尚未建立；[DeepSeek-Coder 许可证](https://github.com/deepseek-ai/DeepSeek-Coder/blob/main/LICENSE-MODEL) 载 10-23，只是 later artifact 日期线索，现代 [Transparency](https://deepseek.com/en/transparency/) 不含本窗档，不用组织创建时间否定其他可能研究发布。 |
| Moonshot / Kimi | [官方平台博客](https://platform.kimi.com/blog) Overview 向下实到 2024-05 最老段；[MoonshotAI 组织](https://api.github.com/orgs/MoonshotAI) 2023-03 已存在。晚于本窗的 Kimi 上线日期检索只找到转述，不写成当日没有技术发布；仍缺原研究公告或 2023-10-04 项目快照。 |
| Z.ai | [正式 Research](https://www.zhipuai.cn/zh/research) 原入口不可访问；[现发布说明](https://docs.z.ai/release-notes/new-released) 是晚期产品；[ChatGLM2 项目](https://github.com/zai-org/ChatGLM2-6B#news) 核到 07-31 32K 等旧事件，[ChatGLM3](https://github.com/zai-org/ChatGLM3) 的 10-27 是 README 基线定义时间，不自行转为发布日期。缺智谱原目录/同期发布。 |
| Seed | [研究入口](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 默认给近期列表；[现 Seed GitHub 组织](https://api.github.com/orgs/ByteDance-Seed) 创建在 2025-03，不能倒推团队或早期 ByteDance 项目不存在。需原 2023 同期机构条目或有证日期、作者和正文的项目原件。 |
| ERNIE | [博客原入口](https://ernie.baidu.com/blog/zh/) 现在回到现站，[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 首页聚焦 4.5/ERNIEKit，未提供当日旧目录；[百度署名的百度世界原公告](https://bkso.baidu.com/tashuo/browse/content?id=c879ed0e20ad44147f34090a) 将 4.0 的事件定到 10-17，不作本日覆盖。需 ERNIE 同期官方博客、发布条目或训练/架构项目原件。 |
| MiMo | [小米 2025Q1 披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 明载首个开源 MiMo 推理模型于 2025-04 引入，所注册的 MiMo 模型研究入口在目标窗不适用；不泛化为小米无其他 AI 研究。 |
| MiniMax | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog) 的研究入口、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、[GitHub 组织](https://api.github.com/orgs/MiniMax-AI) 都没有返回本窗；机构 [招股书里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf) 列 abab5.5 2023-05、Xingye 09、语音模型 11，未列 10-04，但月度里程碑不是当日技术归档。 |

对 12 个机构 URL 以 Wayback Availability `timestamp=20231004150000` 补历史入口。实际取回四份 HTTP 200 原件：[Meta 10-04 12:46Z](https://web.archive.org/web/20231004124638id_/https://ai.meta.com/research/) 读到静态精选六条（LLaMA、机器翻译、Casual Conversations 等，不是当日排序），[OpenAI 10-01](https://web.archive.org/web/20231001133110id_/https://openai.com/research/) 的旧 Research index 读到 09-25 GPT-4V card 等窗前卡，[Anthropic 10-01](https://web.archive.org/web/20231001014752id_/https://anthropic.com/research) 只有主题筛选外壳和不完整历史条目，[Google Pubs 10-01](https://web.archive.org/web/20231001193915id_/https://research.google/pubs/) 有四条带 ID 的精选链接，不含日切片。Meta 捕获在北京 10-04 20:46，连抓取时刻也不是窗口结束。其余返回 DeepMind 2024-03-07、DeepSeek 2023-11-07、Seed 2025-04-27、ERNIE 2025-06-30、智谱 2026-06-28、Kimi 平台 2026-03-30、MiniMax 2026-06-03 或 Qwen 无 closest；不按这些捕获日期推历史无文章。

## 本轮两批 arXiv 线索的分流

首批既有 3 家族不重做。次批 5 篇的保留理由、确版证据与 Books 决定见 [正文 §3–4](../../05/README.md#3-候选与判断)，等待独立复核。MathVista [作者项目 README](https://github.com/lupantech/MathVista#updates) 10-03 条只链接同一 arXiv 正文，没有同期第二个下载体或时区，不能据该条移动 v1；当前主页的后续结果不作 v1 证据。

续查按推理/Agent、模型表示与训练、多模态生成/具身的主题词族筛查 DataCite 单页 12 类标题；并用恢复的 PL/PF/IR、已有 AR/MA/DC 目标栏查漏。用 [arXiv Atom](https://export.arxiv.org/api/query) 的 `id_list=...` 和 `max_results=50` 拉 23 个具名 v1 完整题摘（首包默认仅 10/23，更新后读到 23/23），不把登记簇或全类列表当待办。下表每行 ID 前缀皆为 `2310.`，DOI 为 `10.48550/arXiv.2310.<ID>`；单件 API 核回执均为 `arxiv.content / findable`。其中直接公告或正常最早槽 10-04 00:00Z 加登记上界都落北京本日者，可入后批；会跨日者另列：

| 确版 | Submitted → registered (UTC，日期 10-02/03 → 10-04) | 具体准入增量或处置 |
| --- | --- | --- |
| [01602](https://arxiv.org/abs/2310.01602v1) CAT-LM | 02 19:52:22 → 01:22:12 | 单文件目标 → 预训练显式 code-to-test 配对 → 影响代码数据构建和测试生成；需拆长窗口、过滤采样、训练量和代码覆盖，不讨论漏洞利用。 |
| [01655](https://arxiv.org/abs/2310.01655v1) PolySketchFormer | 02 21:39:04 → 01:23:28 | 二次 softmax → 改内积核并用随机特征和因果块乘法 → 改变长序列计算/质量折衷；不是打破原算子的复杂度。 |
| [01691](https://arxiv.org/abs/2310.01691v1) Prompt Transfer | 02 23:12:21 → 01:24:18 | 连续 prompt 的模型坐标不兼容 → 相对空间配准并搜索目标提示 → 影响跨底座复用；需分清零目标标签与零校准/零搜索。 |
| [01749](https://arxiv.org/abs/2310.01749v1) Stack Attention | 03 02:18:06 → 01:25:42 | 标准注意力缺显式栈偏置 → 可微确定/非确定状态栈 → 对嵌套结构和读写成本有不同选择。 |
| [01779](https://arxiv.org/abs/2310.01779v1) HallE-Switch | 03 04:01:27 → 01:26:24 | VQA 低误报不等长描述可靠 → 分离可见证据和推断的描述模式 → 需要同时验误报、真实覆盖与标记口径。当前题录改为 HallE-Control，采用 v1 标题与实验证据。 |
| [01812](https://arxiv.org/abs/2310.01812v1) PPT | 03 05:55:11 → 01:27:11 | 仅删除或仅聚合 → 按层对低注意与高重复分别处理 → 对视觉 token 瓶颈有设计意义；评估不能直接转给 VLM 推理。 |
| [01824](https://arxiv.org/abs/2310.01824v1) Mini-BEHAVIOR | 03 06:41:18 → 01:27:28 | 具身任务重置与训练成本高 → 可程序化的轻量符号交互环境 → 长程规划可复现与真实物理保真需分账；待核可替代的诊断与基线。 |
| [01846](https://arxiv.org/abs/2310.01846v1) GV-consistency | 03 07:23:22 → 01:27:59 | 总是肯定可伪造生成与验证一致 → 干预目标与选项次序、用配对训练 → 验证器一致性需要独立准确率。 |
| [02003](https://arxiv.org/abs/2310.02003v1) L2MAC | 02 16:55:19 → 01:31:43；用 cs.PL 目标日 `item8`，不用跨日组合 | 有限会话上下文 → 进度/后续指令与外部持久文件分离、逐步检查与重建上下文 → 评价长任务执行需分母、可恢复性与真实验证。 |
| [02054](https://arxiv.org/abs/2310.02054v1) AlignDiff | 03 13:53:08 → 01:32:55 | 固定偏好控制 → 比较标出的属性强度供扩散规划条件及外部选择 → 动态偏好和动作验收需分责。 |
| [02110](https://arxiv.org/abs/2310.02110v1) SIEVE | 03 14:53:53 → 01:34:15 | 图文成对相似度过滤的共享偏差 → 多描述转文字相似后再选择数据 → 比较过滤器本身与 captioner 先验的训练代价。 |
| [02129](https://arxiv.org/abs/2310.02129v1) Knowledge Editing Pitfalls | 03 15:10:46 → 01:34:42 | 只问新事实 → 相冲突连续写入、往返恢复及非目标真实备选 → 参数模型更新不能只验当前 target。 |
| [02170](https://arxiv.org/abs/2310.02170v1) DyLAN | 03 16:05:48 → 01:35:43，同日在 cs.MA Cross | 固定协作拓扑 → 查询相关的成员选择与提前停止 → 要对比同样采样/搜索预算的协作收益。 |
| [02174](https://arxiv.org/abs/2310.02174v1) Ask Again | 03 16:08:41 → 01:35:50 | 单轮正确率掩盖跟进翻转 → 对同题的质疑、反对和延续分开观察 → 区分事实不变时误改与新证据下合理订正。 |
| [02207](https://arxiv.org/abs/2310.02207v1) Space and Time | 03 17:06:52 → 01:36:37 | 只观测实体事实 → 线性读出 + 地域/年代 leave-block-out → 可读结构、探针插值和模型因果使用必须分账。 |
| [02224](https://arxiv.org/abs/2310.02224v1) PrivQA | 03 17:30:33 → 01:37:01 | 拒绝输出条数不能衡量隐私和效用 → 分别看授权不一致与合法请求损失；仅审防御边界，停止绕过操作内容。 |
| [02264](https://arxiv.org/abs/2310.02264v1) Long-Horizon Manipulations | 03 17:59:46 → 01:37:58 | 模型直接动作缺合适约束 → 可检查任务条件传给传统运动原语 → 分开验证高层意图、底层执行和真实回退。 |

题摘已排除 [02168](https://arxiv.org/abs/2310.02168v1) 的人格标签换域（未见通用编辑机制或独立耐久性证据）、[01439](https://arxiv.org/abs/2310.01439v1) 的一般 POMDP ad-hoc teamwork（当日 cs.MA 的文字重合提示只说明有重合，不等撤回；研究对象为符号团队，无 LLM 或当前章节机制变化）、[02071](https://arxiv.org/abs/2310.02071v1) 的异构 GPT4-V 与另一组合系统平均决策准确率（不支持同底座同信息的端到端替代；此轮不采开放真实控制）。

后续定点 Atom `id_list=2310.01612v1,2310.01831v1,2310.02239v1,2310.02304v1` 返回 4/4 完整题摘。以下 DOI 单件响应同为 `arxiv.content / findable`，没有以 Atom 的 updated 当公告：

| 确版 | v1 Submitted → registered（UTC） | 处置 |
| --- | --- | --- |
| [01612](https://arxiv.org/abs/2310.01612v1) | 10-02 20:03:42 → 10-04 01:22:26 | cs.IR 同期 `item17`，旁路移出冻结多层编码的训练路径有增量，作者证据见日报；不扩大到通用推荐检索。 |
| [01728](https://arxiv.org/abs/2310.01728v1) | 10-03 01:31:25 → 10-04 01:25:12 | 原先 23 篇题摘内，已定点确认确版表 6 的 adapter/前缀消融，表 7 未给无骨干版精度，采用受限条件桥结论。 |
| [01831](https://arxiv.org/abs/2310.01831v1) | 10-03 06:55:45 → 10-04 01:27:38 | cs.PL 同期 `item11`；有行为后置条件验证的有限证据，仅防御。 |
| [02239](https://arxiv.org/abs/2310.02239v1) | 10-03 17:49:04 → 10-04 01:37:23 | Atom 更新查询只是补线索；回确版与 DOI 后定窗，图文交错机制见报告。 |
| [02304](https://arxiv.org/abs/2310.02304v1) | 10-03 17:59:32 → 10-05 01:23:43 | 最早正常槽 10-04 00:00Z，登记上界落北京时间 10-05，不能定窗。不审绕过或自动攻击运行；仅同日公告含此 ID 且有可独立采用的防御边界时，才重开日期和防御判断。 |

后批日期待恢复：[01446](https://arxiv.org/abs/2310.01446v1) 算力/提示路由与 [01467](https://arxiv.org/abs/2310.01467v1) FedBPT 冻结参数侧的梯度/通信权衡，v1 提交分别 10-01 12:28:36Z、10-02 16:43:14Z，登记 10-04 01:18:26Z、01:18:55Z，正常最早槽在北京 10-03，不能先列当窗候选。加原来 [01427](https://arxiv.org/abs/2310.01427v1)、[01432](https://arxiv.org/abs/2310.01432v1)，仅在后续找到目标日原公告实际含其 ID 或已有同期带日 exact-v1 的官方正文发布时重开日期；本轮已恢复 PL/PF/IR 没有这四个 ID。

## 复核交接与未闭合范围

- 冲刺检查：日报 §3 与同标题同链接的 §4 各 32 条，其中保留 3 条既有独立收据；其余 29 条已作作者证据/Books 判断，不代表准入或日级独立通过。建议先核六个需 owner 写前讨论的家族（FastGen、Pause Tokens、PolySketchFormer、Stack Attention、HallE-Switch、SIEVE），再核既有覆盖和仅报告结论。
- 来源抽检先看有效日期边界与分母：cs.PL 同期 L2MAC 命中、cs.PF/cs.IR 完整目标栏 versus 失败的大类历史页；再抽 W&B、Bard、球面 CNN、泛 POMDP 和人格编辑。涉及安全与后续异名的仅核所采用的防御/确版证据；不运行实验、不读绕过操作。
- 已用 official Atom id_list 读完前轮延后的 8 个 v1 完整题摘：`01866` 是一般动物群控制的路径优化、`02121` 是传统势场离散迷宫探索、`01630` 是 QAOA 低温互连，均与项目主线机制无关；`01424` 是对既有隐私风险与防御的整理，未见新的防御量化/机制，范围仅核防御侧，不核绕过，排除项须独立抽核；`01870` 精确 v1 §2–3/表 1–2 实为已有解释方法的 API 和 UI 聚合，且 API 吞吐主要受客户端下载限制，不代表服务容量或解释信度，未改系统取舍。
- 尾批实际新增 [02124](https://arxiv.org/abs/2310.02124v1)（10-03 15:05:52Z → 10-04 01:34:35Z，且 cs.MA 同日栏）、[02107](https://arxiv.org/abs/2310.02107v1)（14:51:34Z → 01:34:11Z）与 [02166](https://arxiv.org/abs/2310.02166v1)（15:57:00Z → 01:35:37Z）；三个单件 DOI 均为 `arxiv.content / findable`，联合区间完整在北京时间 10-04。正文给出确版实验位置与 Books 处置。此轮闭合这八条具名队列，不推断原榜缺页无遗漏。
- 外部缺口仅以目标日相关类的 New/Cross 正文及 Replacement、具名跨日的确版同日公告或可证原始全文、以及机构 2023 对应主题的官方/同期目录重开。其余 Ordinary 工作与独立签收不依赖这些外部页面。

## 再续：同期主榜摘录与 OAI 版本恢复

- [同期第三方原始 issue #24](https://github.com/qiaoyuet/arxiv_daily/issues/24#issue-1926666751) 的原始 `createdAt` 为 2023-10-04 17:23:28Z（北京 10-05），不是论文日期。抬头复制的是 `New submissions for Wed, 4 Oct 23`；正文有 186 次 abs 链、83 个不重复 ID，分属四组关键词，不能从去重数推原榜长度。仓 [README](https://github.com/qiaoyuet/arxiv_daily#readme)指向 [原生成器确版](https://github.com/kobiso/get-daily-arxiv-noti/blob/7de7b0d647b9eceabed50dd6aaff6fa06bc8fd47/main.py)，从 `/list/cs/new` 的第一组 `dl` 取论文元数据、用 `h3` 作题名，再按摘要关键词缩表。表中 VENOM 与项目已核同窗的论文 DOI 形成交叉校准；它只可佐证具名 New 命中，非完整榜、不是 Cross/Replacement，也不排未收 ID。远端 API 限流时改从公开 issue HTML 的结构化时间取原字段。
- [FedBPT v1](https://arxiv.org/abs/2310.01467v1)在 #24 的 machine learning 小节，题名、七位作者及根号一致；独立 [OAI cs.CL](https://export.arxiv.org/oai2?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-10-04&until=2023-10-04&set=cs%3Acs%3ACL)目标日唯一 v1 给 10-02 16:43:14Z；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.01467)给 10-04 01:18:55Z 上界。解除前文此一对象的跨日隔离依据是镜像保留的原公告表头和具名正记录，与确版 v1/OAI/DOI 联合；不是单用 OAI datestamp、DOI 或 issue 创建日期。[2024 NVIDIA 同题后稿](https://research.nvidia.com/publication/2024-07_fedbpt-efficient-federated-black-box-prompt-tuning-large-language-models)作者列表和正式日期不同，不取其数值。其他四个跨日 ID 均不在该选集，仍保持隔离。
- 另对 arXiv 10-04 至 10-07 的 `new`、`recent` 查询 CDX。cs 主 `new` 只见 10-07 回放；CL/AI/LG/CV/DC/RO 的 `new` 无捕获，`recent` 所见为 10-07，仍不能恢复所缺整段。[OAI cs](https://export.arxiv.org/oai2?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-10-04&until=2023-10-04&set=cs)实得 366 条，无续页；CL/LG/DC 独立切片分别 56/119/12 条，无续页。只用复原具名版本，目录更新日期可变。SciRate 命中仅作线索：其[导入源代码](https://github.com/scirate/scirate/blob/8822bce6db734765f3b43dbe2eaf846245e9df71/lib/arxiv_import.rb#L71)实为首次同步日或提交推算，不等同期原榜。
- [ToolLLM v1](https://arxiv.org/html/2307.16789v1) 对 [v2](https://arxiv.org/html/2307.16789v2)：v1 已有工具检索和 DFSDT；v2 §3.3/Table 5 新增 APIBench 外域，AST 与幻觉各自报告；Table 3 的原 ReACT／DFSDT 均值为 29.34／48.75，新版为 35.3／63.8，不可混为某机制的受控收益。v2 内表 4 的 oracle 工具和实际 retriever 条件不同。v2 提交 10-03 14:45:48Z，请求只重开带日的 Replacement 或早期可绑定的 exact-v2 官方附件，未获前仅登记差额；不触及攻击式工具用法。
- [RecallM v2](https://arxiv.org/html/2307.02738v2) 对 [v3](https://arxiv.org/html/2307.02738v3)：v2 已有 Hybrid、时序更新与 DuoRC 结果。v3 展开的 Fig.7 是时序样例说明，DuoRC 局部比较未形成新的对照；不重收。MAmmoTH `2309.05653v2→v3` 与扩散采样 `2304.11328v3→v4` 的可见实验表/图文本比较未检出结构变化，不据此断言 PDF 逐字相同或榜段完整。仅有攻防标题的线索不展开攻击细节。
- [VENOM v1](https://arxiv.org/html/2310.02065v1) 在同期摘录正命中；[作者 Zenodo v1](https://zenodo.org/records/8084447)于 06-27 已发布同题容器和 Dockerfile。先隔离早制品与论文初次全文的差额：只可能再收 §7 Fig.15 针对 BERT/GPT2-large 整模及随机 GPT-3 形状单块的时钟拆分；同一制品是否已给出该结果待核早期确版结果清单/正文，不重收稀疏布局、库或已有制品，不读 23.5GB 容器来填发布日期。

## 非作者：确版、可执行余项与机构实际回放

北京时间窗口仍为 2023-10-04。复用了首组三项及四段实际书稿写后回执。下列是独立证据切片，不代尚在发现的候选或整日验收。

- 日期和归属实核：[同期 cs.PL](https://web.archive.org/web/20231007143057id_/https://arxiv.org/list/cs.PL/recent)实得正文、10-04 日期栏内有 L2MAC；[同期第三方 Issue](https://github.com/qiaoyuet/arxiv_daily/issues/24#issue-1926666751)按标题/条目相连读取为 83 个唯一 ID，确含 FedBPT 与 VENOM，不含另四条跨日线索。[FedBPT DOI JSON](https://api.datacite.org/dois/10.48550/arXiv.2310.01467)为 `arxiv.content / findable`，登记上界 10-04 01:18:55Z；与同期摘录一起支持本窗，不用 issue 创建时点替代公开日。四个跨日对象继续按具名确版/原榜重开。
- FedBPT：v1 Table 1 对上 500 参数非 IID SST-2 的 84.17/86.47 与 FedP-tuning 的 87.16；Table 2 的 1.8/6.1 GB 是内存账，不是通信。§§4.2–4.4 的服务器和客户端交换搜索状态/损失，不应把原文单向量估算当全协议，也无端到端隐私论证。维持仅报告；Ch36 已分开一轮载荷契约与本地计算。
- 已核 RAG 无关证据、Ring Attention、MathVista、G–V 一致性、知识编辑、空间/时间读出、PrivQA 防御、可执行后置条件、MiniGPT-5、CAT-LM、连续提示迁移、可微 Stack、PPT、Mini-BEHAVIOR、AlignDiff、DyLAN、Ask Again、长时程动作、Time-LLM、冻结编码器旁路、协作顺序、实例改写及图重排的必要原版切片。代表性反侧：§4 RAG appendix 同为 Llama-2-13B，弱检索混训 68.6 低于无检索对照 69.8，测试条件不同；MathVista 原图与外部 caption/OCR 跨接口；G–V 的一致性 65.1→93.0 不阻止计划题后轮质量 .625→.475；PPT 确版表 3 的 2.5 GFLOPs 档为随机 77.5／规则 78.4／自适应 78.8／反置 76.5，2.7 档才是规则 78.8；KG 重排 .32→.38 只是达到另外已发表的基线，使用金标问题实体且 Graphormer 不升。MiniGPT-5 确版 PDF 实读 MMDialog 相关性 .62→.67 与 IS 20.53→19.63，不把互异量尺作为统一结论。这些正文边界支持报告原有限判断，不生成生产默认。PrivQA、后置条件和行为压测只采用防御评价，不扩大到攻击或复现。
- OpenAI 官 RSS 1481 条按 `[10-03 16Z, 10-04 16Z)` 无项目；[晚端同期目录载荷](https://web.archive.org/web/20231004113219id_/https://openai.com/research/_payload.js)实读 199,697 bytes，首条仍是 10-03 卡，另一不同摘要为 503。[同窗 Twill API 索引](https://web.archive.org/cdx/search/cdx?url=openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net%2Fapi%2Fv1%2Fresearch-publications%2A&from=20231003160000&to=20231004155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest)三个实际 JSON：默认 4/166、专题 safety-alignment/community 4/42、discord 定向 1/1（2022 原条）。前两者首条都是 DALL·E 3 卡，CMS 10-04 02:03:59Z 创建字段不是首公开；[官方回顾](https://openai.com/global-affairs/our-approach-to-frontier-risk/)与 RSS 仍定前窗。缺窗末未存目录和其他分页，只在同期捕获或具名正式原件可读时重开。
- [Meta 10-04 12:46Z FAIR](https://web.archive.org/web/20231004124638id_/https://ai.meta.com/research/)复得 243,245 解码字节，NLLB、Casual Conversations、ArchRepair 等是精选，不是按当日发布枚举。[Seed 年筛 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)带 `x-tt-locale: US` 复得 11 条，按北京时间本窗零，仅现行回填。两者均不宣称无其他当时渠道。
- 同期摘录虽不是原榜，其可读具体题名可以筛。S4 近似对角化 `01698`、LLM 审阅反馈 `01783`、零阶训练 `02025`、HPC 观测 `02120`、扩散编辑 `01506`、模型名与 artifact 身份 `01642` 等未在现表；对相关项继续检查确版、同族、实际差额与 owner。不能仅以现有 33 项和候选格式收口；普通无关主题不转成待审队列。

### 五项实际稿与写前审查

读 [作者五项](LATE-SCREEN.md)及当前 §3–4；83 条摘录、精确 v1 与五个 DataCite 回包实取，登记上界 01:19:51–01:34:29Z 都与发布档期相符。按作者公共题录只用于验证早稿边界。

- **PTD 通过证据与窄写前。** [v1 PDF §§4–5](https://arxiv.org/pdf/2310.01698v1#page=8) 实读：检查给定输入响应和一致频响是两件事；调扰动同时影响谱近似和特征基条件。LRA 表 1 中 S5→S5-PTD 的 Path-X 98.58→98.52，而 Retrieval 91.40→91.51。最坏噪声是特意落在尖峰的 CIFAR 加噪，不是自然噪声通则。Ch22 现有任务频率预校准只改变拟合目标，没有“频响近似目标 × 基变换数值条件”两轴。授权在[固定动力学的预拟合段](../../../../../books/part-02-model/22-long-context.md#从固定动力学走向选择性与耦合)之后加一段，保 DPLR 或已验初始化回退，不重写 SSM 数学、延申为泛化或吞吐。
- **Direct Inversion 通过证据与窄写前。** [v1 架构及 Algorithm 1](https://arxiv.org/pdf/2310.01506v1#page=6) 把同一步反演参考与源重放的差量加回源，不把该量直接加到独立文字条件的目标；源状态仍允许影响目标读取。PIE-Bench 只测 700 个带目标编辑范围的配对、指标与计时不能混用。Ch24 已讲 mask、几何对应、源缓存和目标使用，不直接覆盖为何修复源重放不等修复目标的分支。授权一小段接局部编辑的坐标/更新支持分责，保已验反演、逐图优化或回退；不得用源像素保持为目标指令达到或无损/净省。
- **评审反馈、HPC、命名通过实际稿。** 评审定点在 v1 正文及 Fig.2 对上终审拒稿 47.09/43.80、同馆同年洗牌及模型辅助对点；不比 revision 后的论文质量。HPC v1 §6.2–7 的 64 A100 是具名观察，trace 之后另取 profiler，不扩成所有同伴 rank 或故障率。制品命名在固定 22 页 v1 复得 8,744 隐名筛样、149 离群和人工 4/6 项，按实数不抄跟分母不一致的百分数；四个受管库的 87 离群是另一个人口，不声称仓整体无错。原三个现有 owner 及本报告保留范围不变。

### PTD 与 Direct Inversion 实际写后

复核者：root，非两段写入者。以实际锚点、正文、相邻段和唯一来源注记复点，不把写前许可视为实稿完成。

- [Ch22 实际 PTD 段](../../../../../books/part-02-model/22-long-context.md#ptd-frequency-and-basis-conditioning)接在从训练样本估任务频率的预校准之后、有限算术的递推条件之前。原文 §4 的小扰动、同基变换、两种独立验收均保留；S5 的 Path-X 98.58→98.52 和 Retrieval 91.40→91.51 可复算，段落不给自然噪声或长序列总收益保证，保 DPLR/已验初始化。正文与 `SF-2023-ARXIV-2310-01698` 同锚点，未改后侧 scan。
- [Ch24 实际 Direct Inversion 段](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#direct-inversion-source-only-correction)接几何读取、通向无外部坐标的特征对应。v1 Alg. 1 的差量只进源分支；共享编辑器仍可读参考。PDF Tables 1–2 的 P2P/SD1.4 非编辑 PSNR 17.87→27.22 dB、编辑 CLIP 22.44→22.10 与局部测时 28.17/148.48/18.22 s 均不合并成无损或全面加速。反演、轨迹驻留、两路去噪以及回退已写；`SF-2023-ARXIV-2310-01506` 与实段同处。

结论：两处实际写后通过，不覆盖后续候选或整日验收；当日六个实际 Books 改动的回执齐全。

## 余项与整日报独立结论

复核者：主对话（非本日报作者），配合 [Boyle 的两项实际稿和四条机构排除](CALIBRATION.md)。复用首批 3 项、前组 23 项和 FedBPT、Issue 五项，逐个对照家族而不以原文的阶段计数相加。该等回执加下列 6 项、Boyle 的两项，覆盖 §3/4 的 40 个唯一家族；六处 Books 实际写入分别核过，不用 PRE 代替实际读回。

| 余项 | 实际稿检查与 Books 决定 |
| --- | --- |
| FastGen | v1 §3.2–3.4 / Table 1 的逐头当前请求档、95% 44.9%/44.2%、98% 36.0%/49.8% 已回对，状态预算与质量分开。复用 Ch45 写后，无运行性能保证。 |
| Pause Tokens | v1 §§3–6、Appendix C 对 200B 的混合 token 条件、标准/适配的 7.5/8.5 和去占位反侧；预置位置非逐步生成。复用 Ch18 写后。 |
| PolySketchFormer | v1 Tables 1–2 的 12.8/13.1/14.8 与另一测试的 4K 3.1/3.5、16K 1.1/.44 分账；不是原核精确算法或端到端 SLO。复用 Ch22 写后。 |
| HallE-Switch | v1 §§2–4/Table 7 的 17.10/25.30 与覆盖 37.60/33.58，依赖是否排除输出中标识的推断对象；标识不是事实。Ch23 现有写入/读取分账，切换实验只保日报。 |
| L2MAC | 具名 ID 在当日 cs.PL Cross；v1 §6/Table 2 只核三组普通软件任务、10 seeds、GPT-4 判 Features 和自产测试通过数量。独立评分调用不是独立真实验收，与单次配同工具并不等 token；Ch81 已有持久工作区、权限和独立恢复证据。不读行动或自动化程序。 |
| SIEVE | v1 §§3–4/Tables 1–3 的保留原配对非替换监督；中池 34.6/32.8、大池 52.3/52.9 和不同检索切片交叉验证，混合不是独立因果。复用 Ch27 写后。 |

新增四条有界排除复点（只作筛选回执，不入候选）：[01818 AutoLoRa](https://arxiv.org/pdf/2310.01818v1)限定于下游视觉任务的防御训练，未提供 LLM 的可采用取舍，不读构造或规避；[01830](https://arxiv.org/pdf/2310.01830v1)是合成图像作数据的综述，没有该窗新配比的受控对照；[01936](https://arxiv.org/pdf/2310.01936v1)的书刊 OCR/检测/版面组合确在一千图文小切片提升 CLIP 检索，止于复用现成工具和领域数据制备，不当通用 LLM 数字档案质量或事实证据；[02040 Jury](https://arxiv.org/pdf/2310.02040v1) Fig.2 的局部 CPU 并行比较不认证指标可比性、框架因果或新调度机制，[PyPI 0.0.2](https://pypi.org/project/jury/0.0.2/)已有 2021 发布，不把作者论文等同工具初次公开。其它已核代表性排除类型包括安全防御边界、一般领域不相关和具名版本差；不把剩余宽输入当全量审核。

日级独立处置：日期和材料身份按已恢复的小类原榜、OAI 具名版次与 DOI/公告约束分别核对；三种证据不能合为原版全榜。已检查当窗 OpenAI 实际目录与主题切片、Anthropic 具名发布、Meta 旧精选以及 Seed 年度返回，保其范围，不推未存档的页面。缺大类/修订原榜、具名跨日或未可比早稿、历史机构目录与暂停源均只按 §5 的精确条件重开，不支持本窗正面证据、Books 或无遗漏断言。没有仍可执行的普通待办。结论：40 家族及当窗验收通过；不宣称复现或全网无遗漏。
