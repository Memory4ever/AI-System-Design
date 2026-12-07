# 2025-05-28 Daily：来源与续跑记录

窗口为北京时间 2025-05-27 自然日。2026-11-23 15:11 起 +08:00 独立从原始来源恢复；不使用 Weekly 候选反推。以下是收集与筛选状态，不是来源完整或独立 DAY 声明。

## arXiv 公告与查找边界

- [Internet Archive availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250527100000) 返回 200 快照 `20250527100226`；[原始 arXiv `/list/cs/new` 捕获](https://web.archive.org/web/20250527100226id_/https://arxiv.org/list/cs/new) 实读 5,966,082 bytes，页头 `Showing new listings for Tuesday, 27 May 2025`。10:02:26 UTC 是快照捕获，不是逐篇首公开时刻。New `1–1349` 和 Cross `1350–1467` 全在首页；首页只含 Replacement `1468–2000`（533/910）。列表数字不是相关候选数。依赖该项日期时记录具体序号和版本，不以 abs 的 submission history 字段充作公开日期。
- 主题入口：CL/LG/AI/DC 的 KV 精度与迁移、长上下文 prefill、draft/verify、MoE、训练调度、过程监督、Agent search；CV/RO 的 action-conditioned transition、VLA、跨模态推断与生成；AR/PL/OS/PF 的 GPU inference、kernel/执行与资源；IR/MA 的检索轨迹及多智能体。用标题、学科及摘要语义筛，不以整个 `cs` 的列表行数构造全量待审队列。补看 [5 月 28 日 `/list/cs/recent` 快照](https://web.archive.org/web/20250528163741id_/http://arxiv.org/list/cs/recent) 的 `skip=751` 指向 5 月 27 日批次；并看同捕获 AR/PL/OS/PF 的 5 月 27 日可见部分作系统支线补检，不用该截片代替 New。
- 首页 relevant replacements 只定点看评论/精确版本有实质变化或纠错信号者，不假设所有重投都改内容。针对原分页链接 `/list/cs/new?skip=2000&show=2000` 的 [availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew%3Fskip%3D2000%26show%3D2000&timestamp=20250527100000) 返回 `20250520050421`，非本日尾页。未把不可见的 377 个历史替换当作无命中。TailorKV 的 v2 submission 在 5 月 27 日 03:16:32 UTC，同日 New 原始条目指向 v1；因其紧邻公告做了必要 [v2](https://arxiv.org/html/2505.19586v2) 文本定点比较，变化含机构标注、构建资产路径和文字修订，方法与关键表没有改变本报告命题，不把 v2 当作新贡献/另行评分，也不把其提交时间当当窗修订公告。
- 未执行任何材料实现或实验。没有以投递时间、会议年份或后续改版替代本窗原文。原公告可由上述快照复取；已经读取的 exact-v1 原文和定位见下表。

## 初筛、首批独立准入及证据索引

正例首批（NSNQuant、PM-KVQ、SharePrefill）和负例（图学习综述、OmniGenBench）已给 root 独立准入校准，通过范围限此批；标准项仍需独立核查证据及处置。OmniGenBench §4.2 实查的是仅统计三位人类评审一致的样本，不能验证争议样本上的替代性；其广泛任务分类和有限一致性对照并未单独改变通用评价合同。图学习综述 #180 的核心是既有 LLM 对图学习下游问题的组织，不提供上游设计反证或新机制。

| 序号与版本 | 必要原件定位 | 当前结论 / 未决 |
| --- | --- | --- |
| #42 [NSNQuant v1](https://arxiv.org/html/2505.18231v1) | §§3.2–3.6、4.1、4.5–4.6，T1–5 | 分布先变换再用合成高斯训练码本，所谓 calibration-free 不等于不做码本离线训练，也不等于所有层都标准化。第一道 token normalization 的消融影响最大，第二道影响小；kernel 对照和任务准确率分验。 |
| #271 [PM-KVQ v1](https://arxiv.org/html/2505.18610v1) | §§3.1–3.4、4.1–4.3，T2–4，App C | 渐进降位、按块预算及 RoPE 位置插值三路作用不同。A100 服务器是 fake quantization 评估；2-bit 70B 蒸馏模型 AIME-2024 表中 full/KIVI/PM 分别 69.14/51.88/64.79（pass@1，%）；无真实低比特 engine、带宽、生产显存或 MLA 结论。 |
| #533 [WorldEval v1](https://arxiv.org/html/2505.19017v1) | §§3.1–3.3、4.1–4.3，T2、Fig.4、App A | policy decoder 前的 action latent 参与视频条件，配对实测检验排序，不是硬件动作轨迹的逐样本复写；四类 policy/给定 manipulation 环境，画面伪影会改变 judge。异常例不构成安全检测灵敏度、控制放行或 real-world 替代。 |
| #651 [DREAM v1](https://arxiv.org/html/2505.19201v1) | §§2.2、3.1–3.3、4–5，T1–3 | target 中间特征连接 draft，低熵选择指导训练、视觉压缩只推给 draft；图像细节敏感的任务和有温度采样接受跨度仍低，GPU/任务范围内比较；不能把 drafter 视觉裁剪移到 target 或推出端到端 SLO。 |
| #707 [100-LongBench v1](https://arxiv.org/html/2505.19293v1) | §§2–3.3、4.2–4.4，T4–5、Limitations | 按任务构造可控长度，QA 加无上下文先验过滤，独立比较短窗 base 与随长度掉分；base 近零难解释，补入片段可能改变 distractor 分布。RULER 的交叉结果也是受配置限定，不是统一排行榜。 |
| #900 [SharePrefill v1](https://arxiv.org/html/2505.19578v1) | §§3–5.2、6–7，T1–2、Fig.4–5、Limitations | 第一阶段选相似 head 组，推理时少数 head 动态近似构造真当前输入的模式，其他 head 复用 mask，不复用 attention 输出；Llama/Qwen 单 A100 的 prefill 实验才成立，不能转为对任意 head、decode 或跨卡通信的保证。 |
| #904 [TailorKV v1](https://arxiv.org/html/2505.19586v1) | §§3–5.4，T1–4、Fig.7–9、Limitations | 全局依赖层保全 token 低位 KV，较稀疏层保留可按 query 取回的高精度 host KV；A100/3090 CPU–GPU 配置与上下文长度决定何者划算。prefill 传输并不完全重叠，单设备可运行不能证明并发 SLA。 |
| #949 [MoESD v1](https://arxiv.org/html/2505.19645v1) | §§3.1–3.3、4–5，T1、Fig.2–3 | acceptance 与 target multi-token/single-token cost 分开；低 batch 唤醒更多 expert，中 batch 高覆盖但 FFN 仍内存受限，高 batch 吃算力。均匀 i.i.d. 路由、KV 非主导和两类匿名 80GB 卡限制外推；极端改 top-k 同时引入 attention 主导。Ch48 前置独立比较待返回。 |
| #1264 [Long-Context State-Space Video World Models v1](https://arxiv.org/html/2505.20171v1) | §§4.1–4.3、5.2–5.4、6，T2–5、Fig.8 | 块内 causal scan 把时间相邻 token 拉近，固定局部帧窗负责跨块细节，随机干净过去前缀减轻训练只看邻帧的捷径。消融中无块 scan、极小块、去干净前缀均退，完整 causal 在 Maze 仍更好。Fig.8 推理测单次局部 attention + 状态更新，不是视频每秒帧数；§6 明说未实时、超过训练窗记忆受限、仅低分辨率合成环境。Ch25 前置独立比较待返回。 |
| #1295 [FLAME-MoE v1](https://arxiv.org/html/2505.20225v1) | §§4.1–4.3、5.1–5.3、6.1–6.3，T3、Fig.4–6 | 同训练代码/预算的公开研究套件有 checkpoint trajectory，具体增量是给定 top-8/64 与共享专家的早期路由重合、后续 token specialization 区分，不能据重合早期上升说明可以冻结 router 或普遍外推 FLOP 配比、系统效率。 |

## 当前明确续跑位置

- 后续主题线索 #281 `2505.18629`、#295 `2505.18650`、#820 `2505.19475`、#914 `2505.19602`、#921 `2505.19609`、#927 `2505.19616`、#946 `2505.19640`、#988 `2505.19700`、#1095 `2505.19893`、#1238 `2505.20128` 已读 v1 必要方法、对照与限制，具体处置已进入日报 §3–4。#218 `2505.18536` 是 RFT 文献整理/立场与未来建议，无原始机制测试；#4 [MDI-LLM](https://arxiv.org/html/2505.18164v1) §§III.C–D、IV 用标准流水交错不同请求、各 stage 对各请求保存本层 KV；实物有限切片展示 1.1B 可驻留，但没有不同带宽和真实输入延迟的可转用阈值，300M 对照单字符 prompt，新增设定不足以改变现有流水或 KV 权责判断。两项均未入选。
- v2/v3 等替换：#1517 [BurstGPT v5](https://arxiv.org/abs/2401.17644v5) 对 v4 的摘要中数据期/样本规模及主张相同，无必要变更提示；#1795 [PRESERVE v2](https://arxiv.org/abs/2501.08192v2) 对 v1 仅缩改表述，既有 1.6× 和 1.25×、L2 cost 探索均非本次新；#1967 [InftyThink v3](https://arxiv.org/abs/2503.06692v3) 对 v2 摘要一致、无实际变更提示。#1562 SliM-LLM v2 新 SBA/ILP、MSE/KL 与附模型对照；#1628 NanoFlow v2 优化区间下限改变、已有成本模型重述且新增/扩写干涉证据；#1859 CMoE v2 新配置化延迟和质量对照，三项已深入核对见日报 §4。只复查影响处置的差异，不无限追各版。#1806 NExtLong v2、#1901 APB v2、#1929 CORAL v3 的公告只有接收档次的备注，不能据此断言实质修订；有具体变更证据时定点重开，不做总历史穷举。
- 独立 DAY 看日报 §2 源级切片、§3–4 全部拟入选项、上述具名修订/排除与停止边界。Ch48/Ch25 已实际写入并由独立 `/root` 写后复核（两标记 `SF-2025-ARXIV-2505-19645` / `SF-2025-ARXIV-2505-20171`）；V3 结构检查不代替日级验收。不得把普通待办改写成外部终态以绕过检查。

## 机构查询补足及外部边界

- 2026-11-23 15:24–15:42 +08:00，由 05-24～05-31 的域限定模型/训练/系统关键字，补 `"May 27, 2025"` / `"2025-05-27"` 定位命中，最终只引用原始入口。聚合抓取先遇 TLS 错误，定点重试恢复回放；`id_` 回放若返回 gzip 字节先解压，不能把原压缩体作无文本或无命中。以下是已实读及停止边界；不扩大到宣传、领域生物或攻击材料。
- OpenAI [官方 RSS](https://openai.com/news/rss.xml) 1,422 条；解析 `<pubDate>` 转 +08:00。目标邻接是 #852 05-29 08:00、#853 05-23 08:00；两者之间无第 3 条。历史 [研究索引 05-25](https://web.archive.org/web/20250525045457id_/https://openai.com/research/index/) 佐证 05-23 系统卡是此前最新可见；日内状态页故障不是发布或论文。
- Anthropic [Research 06-01](https://web.archive.org/web/20250601045734id_/https://www.anthropic.com/research) 提取 70 个去重 `publishedOn,slug` 对；05-29 12:13 UTC `open-source-circuit-tracing` 与 04-28 09:36 UTC `impact-software-development` 为本窗两侧相邻。公开日以 `publishedOn` 而非 sitemap `lastmod`，05-27 sitemap 命中仅条款。
- Google [05-28 DeepMind Blog](https://web.archive.org/web/20250528191233id_/https://deepmind.google/discover/blog)、[05-28 Google Research Blog](https://web.archive.org/web/20250528125510id_/https://research.google/blog/) 回放结束处分别见最新 05-20、05-23；[06-03 Pubs](https://web.archive.org/web/20250603014342id_/https://research.google/pubs/) 可见首页没有可按首公开日遍历的流，不能把年份代作日历。已明确停查的项目不打开、不取同身份备选；其余官方日期范围与源缺口分记。
- Meta [Blog 05-28](https://web.archive.org/web/20250528130416id_/https://ai.meta.com/blog/) 的可见相关日期最新 05-21。站内检索 `global_search/?page=5` 的 05-27 PLM Data 是展示日期，转到 [Meta 原始数据页](https://ai.meta.com/datasets/plm-data/) 为 04-17，官方 repo README 的 PLM 发布时间同为 04-17。不据页面外层日期声称新 artifact。
- DeepSeek [官方发布目录](https://api-docs.deepseek.com/news/news250528/) 03-25 和 05-28 两个相邻发布跨窗，后一个属于 05-28。Qwen [静态旧 Blog 二页](https://qwenlm.github.io/blog/page/2/) 04-29 与 06-05 跨窗；正式博客与题名中版本日期不同。Kimi 从 Blog 归档切片转精确 API changelog（两侧 05-20 和 07-11），不把 post 后来更新当发布。
- Seed [归档论文首页](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers) 20 条日期降序窗口 08-13～05-31，下一页是客户端按钮，不假设已处理。官方中文限定 `"2025-05-27"` 与该域得到 [PaSa](https://seed.bytedance.com/zh/public_papers/pasa-an-llm-agent-for-comprehensive-academic-paper-search)，入口为不带版本的 `/pdf/2501.10120`；[1 月纸稿的原始 arXiv](https://arxiv.org/abs/2501.10120v1) 及作者开放 repo 早于本窗。定点 v2 增加/重列抽样评价和局限，提交时间 05-27 11:01:29 UTC，晚于 `/new` 同日捕获，未获得“本窗可访问精确 v2 正文”的证据。不可用官网摘要反推 v2。当窗发现后只恢复确切公告与精确内容，不重跑 Venue。其他非本项目范围结果不打开正文，不从首页外推日期覆盖。
- Z.ai / Kimi / Seed / MiMo / MiniMax 用 GitHub Search API 查询 `org:<org> created:2025-05-24..2025-05-31`（`zai-org` / `MoonshotAI` / `ByteDance-Seed` / `XiaomiMiMo` / `MiniMax-AI`）；只返回 MiMo-VL，`created_at=2025-05-29T06:40:28Z`，不代首公开时间。Z.ai [原 GLM-4 News](https://github.com/zai-org/GLM-4#readme) 04-14 与 07-02 两侧；MiMo [Paper](https://mimo.xiaomi.com/) 05-12 与 06-04 两侧。MiniMax 原始模型发布 05-16 Speech 02、06-16 M1。ERNIE [06-30 正式技术 Blog](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/) 当时唯一正文为 ERNIE 4.5，另外定点看 [Baidu 05-21 季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results/) 的技术线索，未作为技术机制证据。

## 独立 DAY 反馈后的同窗局部补审

独立复核在同一份 05-27 公告中指出漏筛：以宽主题取得的前一版首轮未充分捕获排序识别下界、优化理论、通信表示与语言/任务切片等研究；本次只复核指出的十条 New，原 23 个家族及 Books 证据复用，不重跑。公告序号与精确 v1 如下；#1137、#1286、#1330 的归档列表未挂 HTML 快链，分别由相同 arXiv ID 恢复 v1 原文。当前 abs 同查版本与明显撤回/勘误，不用 submission date 归档；#1330 v2 12:33:43 UTC 提交晚于同日归档捕获，v3 又晚至 9 月，不将提交时刻冒充 05-27 的重要修订。

| 公告与原件 | 定点证据与处置 |
| --- | --- |
| #236 [PacTrain](https://arxiv.org/html/2505.18563v1) | §§III.B–D、IV.A–C/Fig.3：固定 mask 使 worker 压缩坐标对齐，实测是八 A40 的 CIFAR 视觉网络、100/500/1000 Mbps，batch 通常 32；通用 LLM 提速不采。 |
| #289 [Skip-Thinking](https://arxiv.org/html/2505.18642v1) | §§4.1–4.3、5.2–5.5/T1/T4/Limitations：显式中间块由模型去块后的答案验收，继续暴露完整 rationale，不等因果分解；定点小模型及任务差异。 |
| #670 [Linear bigram optimization](https://arxiv.org/html/2505.19227v1) | §§2–4/Fig.2/§5：one-hot 最小二乘、词频条件与确定性 step；词表尺度支持比较 GD 与 sign proxy，不是 Adam 或墙钟。 |
| #739 [ASTRA](https://arxiv.org/html/2505.19342v1) | §§3.1–3.3、4.1–4.4/Fig.3–5/T3–5：full model replicas，本地原精度/远端 VQ，噪声仅训练；延迟范围限输入编码与受限网络，不覆盖多设备自回归 decode。 |
| #849 [Causal Distillation](https://arxiv.org/html/2505.19511v1) | 排除。§§3.2/4.1–4.5 的 CEC 比较学生解释与 GPT-4 解释的句级语义对齐；对不同分数作配对检验不是与独立因果真值一致的检验，且原文有补错中间因果链的反面案例。没有超出一般模仿式蒸馏和相似度读出的可核机制/条件。 |
| #1049 [EMLoC](https://arxiv.org/html/2505.19812v1) | §§3.1–3.3、4.1–4.3/T5 支持逐 chunk KV、逐层 JS 保留与极端压缩退化，非贡献否定。但 [基线 repo 05-23 提交](https://github.com/Zehong-Ma/EMLoC/blob/0aefa60e92b24328825c48a1c87f515821e8c70c/README.md) 说 05-04 发布论文与代码；repo `created_at=2025-05-23T03:25:36Z`，日期不混用。[OpenReview forum](https://openreview.net/forum?id=6Rvs8jluQP) 遇人机验证，公开 notes API 403，归档 availability 对 05-27 只返回 `20260122011325`；[PDF](https://openreview.net/pdf?id=6Rvs8jluQP) 与 [7 月官方论文](https://proceedings.mlr.press/v267/ma25v.html) 核对同身份、摘要与核心方法，未见当窗实质增量但不提供确切较早首次日期。作为较早来源线索隔离，不作为本日首发证据。 |
| #1135 [MiniLongBench](https://arxiv.org/html/2505.19959v1) | §§3–5/Fig.5/App B/G/Limitations：直接 rank 与重建 rank 分开；未见模型验证与过度压缩退化，标签池的前置费不可忽略。 |
| #1137 [The Limits of Preference Data](https://arxiv.org/html/2505.19964v1) | §§2、3.1–3.2、App A.1 与 §4 必要边界：固定能力集合、受限路由令多个输入耦合，相同 ordinal 可对应不同全局效用选择。Ch31 实际行 638，标记 `SF-2025-ARXIV-2505-19964`，独立 `/root` 已对该行与前后完整上下文通过写后复核；段落加换行的 SHA256 `f51d561e62d51e5f87745af0ee1cb8a93c0ac4c7e4c3a1d581c0999f40688e49`。 |
| #1286 [GPUMC](https://arxiv.org/html/2505.20207v1) | §§3/4.3/5.1–5.2：核受限语义和防御性验证边界，不复现缺陷或用于攻击；Ch49 已有按 scope、模型完备性和保守回退的可读正文。 |
| #1330 [Long-context quantization](https://arxiv.org/html/2505.20276v1) | §§2–3/Fig.3–8/Limitations：分量化法/模型/语言/上下文/任务，检索、拒答和约束遵循不同，Ch49 已要求按语言及任务切片，新增证据保留在日报。 |
