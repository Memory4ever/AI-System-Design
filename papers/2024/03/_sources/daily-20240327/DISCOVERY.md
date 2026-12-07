# 2024-03-27 Daily — 发现、归属与初筛

窗口为 `2024-03-26 ～ 2024-03-26`（UTC+08:00）；本轮检查自 `2026-12-03 09:24 +08:00` 开始，记录以检查日仍可取得的历史原件为限。历史补跑，不是 2026-12-03 日报；不使用周报反推、不使用 Catchup、不恢复用户暂停的来源。

## arXiv：公告发现与停止位置

- 原件：[arXiv CS 新榜的 2024-03-26 存档捕获](https://web.archive.org/web/20240326053350id_/https://arxiv.org/list/cs/new)，UTC 捕获 `20240326053350`。原网页的日期行写明 *announced Tue, 26 Mar 24*；捕获时间落在北京时间 03-26。按 [arXiv 公告说明](https://info.arxiv.org/help/availability.html)，美东上一日晚间例行公告在北京时间当日早间，使用官方榜标签和捕获作日期证据；既不把 UTC 提交栏当公告日期，也不补精确发布时间。例：`2403.15447` v1 提交于 03-18，但列于本日新榜，未发现更早公开正文；按提交日硬切会漏掉。
- 原件 1–1427（新 806、交叉 105、修订 516；SHA-256 `fafb8d3c8c11942834ef4c115e4c9c82469cd7c5fe320c584aa30ba6f03ab092`）；这些是榜面行，不是完成题摘的候选，也不是 1427 篇本日首发。先按 arXiv 根 ID 归并不同分类和机构链接；精确版本正文、版本页与榜段分开保存证据。新/交叉从头到末按下列主题作标题补检，修订只看明确相关或纠错/安全信号；没有所谓“该日所有技术原件”的全网保证。
- `CL/LG/AI`：语言模型和 Transformer/SSM、pretrain loss/data mixture、LoRA/对齐、推理/压缩、context/index、Agent 执行、评价基线/消融；`DC/AR/PL/OS/PF`：异构 GPU、parallelism、kernel/autotuning、queue、内存和运行时；`CV/RO`：多模态 audio-visual/interleaving、视觉 token、图文表示/视频、扩散/flow 与控制策略；`IR/MA`：检索排序、多 agent/专家路由。题目模糊及可能相关的看榜上完整摘要；缩窄掉医疗、材料、通用图模型、推荐、传统 NLP 和非大模型通用并行应用。不因清单名称或关键词肯定贡献。
- 对保留项目以官方 `/abs/<ID>` 的 submission history、comments 检查撤回/更正与版本；榜上没有对应重要信号时不遍历版本史。正向正文只引 `v1` 或修订的精确版本；§3–4 是实际入选、关闭点和证据定位，不给明确排除计分。基础安全材料只保留防御、边界或评测判断。

## 来源切片与停止点

| 来源 | 实际入口及停止位置 | 处置 |
| --- | --- | --- |
| OpenAI | [研究入口](https://openai.com/research/)＋[官方 RSS](https://openai.com/news/rss.xml)，三月条目以 GMT 直接比对 `[03-25 16Z,03-26 16Z)`；相邻 [Sora first impressions](https://openai.com/index/sora-first-impressions/) `03-25 00Z`、[Zelma](https://openai.com/index/zelma/) `03-28 00Z` | 产品展示/教育应用均不作本日研究条目，官方已见 RSS 无窗内机制正文 |
| Anthropic | [Research](https://www.anthropic.com/research)＋[新闻技术目录](https://www.anthropic.com/news)，用当月 Claude 3、Haiku 与后继 April 公开研究作边界；补检官方域窗口 `2024-03-25…27`、Claude/research/system | 该官方可见、定点核对切片未定位当日新增；不是 Anthropic 当日全部网页枚举 |
| Google | [DeepMind News P9](https://deepmind.google/blog/page/9/) 三月标题夹在四月、二月；日期级回到 SIMA、TacticAI 作者专页；[Google Research 三月博客](https://research.google/blog/2024/?month=3) 逐卡到 03-29、28、20、14、12、11、08；[Google Research Publications](https://research.google/pubs/) 题名/官方域按模型、推理、训练、Agent 定点补检 | 无新增本日项目候选；Google 论文库并非可导出的完整逐日历史公榜，不能为全量覆盖担保 |
| Meta | [Blog P8](https://ai.meta.com/blog/?page=8) 历史控制＋[robotics publication 目录](https://ai.meta.com/results/?content_types%5B0%5D=publication&research_areas%5B0%5D=robotics) 核查明确的 03-26 卡片 | [When should we prefer Decision Transformers…](https://ai.meta.com/research/publications/when-should-we-prefer-decision-transformers-for-offline-reinforcement-learning/) 是官网登记；同核心早稿 [2305.14550v1](https://arxiv.org/abs/2305.14550v1)，未见登记中改变离线 RL 比较的独立机制/RFC，不把旧材料改日期 |
| Qwen | [官方 blog 历史页](https://qwenlm.github.io/blog/page/8/) 三月/四月条目，回读 [Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/) 发布 `03-28 11:31 +08:00` | 紧邻控制不落窗，所见窗口无新增 |
| DeepSeek | [主页](https://www.deepseek.com/) 的旧档没有可枚举日期；[DeepSeek-VL 项目](https://github.com/deepseek-ai/DeepSeek-VL) 时间线至 03-14 并核 [DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math) 与 arXiv 当日名单 | 03-11 VL artifact、03-14 demo 均出窗；官方本窗无明确新身份，主页历史目录的缺失单列 |
| Moonshot | [Kimi Platform Blog](https://platform.kimi.com/blog) 现有可见历史页，较早可见 `2024-05-29`；[GitHub](https://github.com/MoonshotAI) 以及姓名/域名与 03-25…27 上下文定点检索 | 不能由五月以后目录断言三月零命中；未取得当日历史技术索引 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research) 和 [release notes](https://docs.z.ai/release-notes/new-released)；旧 THUDM 路线查 [ChatGLM3](https://github.com/THUDM/ChatGLM3)/[GLM-4](https://github.com/THUDM/GLM-4) 和 arXiv 当日切片 | 无具名窗内新增；现行 Research/notes 不能枚举完整 2024 日窗 |
| ByteDance Seed | [论文目录](https://seed.bytedance.com/en/public_papers)、[Research/Blog](https://seed.bytedance.com/en/research) 与 [GitHub](https://github.com/ByteDance-Seed)；官方 2024 返回按 `ArticleType` 两组、offset `0/20/40`，论文实得 `19+18+10=47 / 52`，博客 `2+0+0=2 / 31`；用 `ArticleMeta.PublishDate` 比对当天范围 | 可见条目无本窗新增；论文 5 条、博客 29 条缺失，合并至 §5，不以空切片作完全覆盖依据。GitHub 的现行 Seed 团队简介证团队 2023 已成立，不作 2024 不适用 |
| Baidu | [ERNIE 技术入口](https://ernie.baidu.com/blog/zh/) 旧 URL 当前路由到新站，检查 [现行研究目录](https://ernie.baidu.com/zh/research/)＋[ERNIE 官方仓](https://github.com/PaddlePaddle/ERNIE) 与定点搜索早代文心、预训练/推理工程 | 未见窗内具名；旧原始博客缺逐日入口 |
| MiMo | [官方项目](https://github.com/XiaomiMiMo) 对照 [小米披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a)，首个公开 MiMo 推理语言模型于 2025-04 发布 | 本窗小米 MiMo 来源不适用，不等于小米此前无任何 AI 研究 |
| MiniMax | [英文 Tech/Research](https://www.minimax.io/blog)＋[中文 Blog](https://www.minimaxi.com/blog)＋[GitHub](https://github.com/MiniMax-AI)：当前公开技术目录早段主要为 2025，补检 2024 abab 系列与官方公告 | 未取得窗内历史技术档，现行目录无法证明 2024 日窗完整 |
| MLCommons（按需日期控制） | [MLPerf v4.0 正式结果](https://mlcommons.org/2024/03/mlperf-inference-v4/) 与 [Llama2‑70B 新 workload](https://mlcommons.org/2024/03/mlperf-llama2-70b/) 均注明 2024-03-27；厂商发布受同一轮次约束 | 在本窗未触发；不把次日公告倒填、不扩扫任何其他按需来源 |
| Stability AI（表外定点） | [发行页](https://stability.ai/news-updates/introducing-stable-code-instruct-3b) HTML 原字段 `"datePublished":"2024-03-25T19:07:00+0000"` → `2024-03-26 03:07 +08:00`；该页链接 [Stable Code Technical Report](https://stability.ai/s/Stable_Code_TechReport_release.pdf)，以作者报告而不是可见的美西日标签、PDF metadata 或权重仓时间定公开事件 | 技术披露独立入选；旧 artifact 仅去重，不扩大厂商扫描面 |

## 代表性处置与修订判别

- [LoRAG](https://arxiv.org/abs/2403.15450v1)：读完整题摘，生成—再检索迭代与 BLEU/ROUGE 不是新的检索停止、预算或依赖边界；[What Are Tools Anyway?](https://arxiv.org/abs/2403.15452v1) 汇总工具综述、定义迁移但未提出本窗新的执行/能力证据；[Vi-Mistral-X](https://arxiv.org/abs/2403.15470v1)、[RakutenAI-7B](https://arxiv.org/abs/2403.15484v1) 多语适配结果，未以独立对照改变配比、词表迁移或长期验证判断。
- [WoLF](https://arxiv.org/abs/2403.15456v1) 胸片专用，[VLM-CPL](https://arxiv.org/abs/2403.15836v1) 病理图像，[TablePuppet](https://arxiv.org/abs/2403.15839v1) 关系表联邦学习，[LARA](https://arxiv.org/abs/2403.16504v1) 多轮意图分类：应用域或负载不落主线，仅作分层范围抽样；不采用。[LCM-LoRA 同名条](https://arxiv.org/abs/2403.16024v1) 混合离散输运方程与已有生成加速复述，[Latent Consistency Models 实际机制](https://arxiv.org/abs/2310.04378v3) 不是其本日新增内容。
- [PaPr](https://arxiv.org/html/2403.16020v1) 图像/视频分类上按轻量 ConvNet 提前选择 ViT patches，§4–5 不支持多模态生成/LM 的视觉证据保真或接口重用，本日不按 VLM 加速收录；[CoverUp](https://arxiv.org/abs/2403.16218v1) 是 coverage-guided 单元测试生成工具，优化测试行覆盖，缺本项目可复用的代理预算/恢复/协议证据；[SSM Overview](https://arxiv.org/html/2403.16899v1) 控制论综述和已有序列任务性能横截面，非新 SSM 状态/训练分支，未见从 benchmark 推出超出现有适用条件的新反证。
- [MonoPara](https://arxiv.org/html/2403.16038v1)、[Centered Masking](https://arxiv.org/html/2403.15837v1) 入选为受控的目标模型输入敏感与采样先验，不能和单场景 prompt 优化混同。[EdgeSplit](https://arxiv.org/html/2403.15815v1) 主证据异构边设备的 CNN/split-learning 时延与带宽，未改变所覆盖训练集群的 PP/collective 约束；[InstUPR](https://arxiv.org/html/2403.16435v1) MS MARCO 段落重排改为指令 readout，没有接入检索增强生成证据的新增机制或约束。[Elysium](https://arxiv.org/abs/2403.16558v1) 增添逐物体定位问答和监督，未给出在统一预算下改变音画时钟/状态建模的对照，另非该日 AVicuna 的来源重复。
- [2403.16365](https://arxiv.org/abs/2403.16365v1)、[2403.16432](https://arxiv.org/abs/2403.16432v1) 攻击方法类，仅记录未采用，不保留可操作步骤或示例。面向防御的证据仅保留模型检查权限、可观测分母和独立验收限制。
- 修订比较只定点读更改处，不重算 v1。CacheGen [v4](https://arxiv.org/html/2310.07240v4) 与 v3 同一 §7/Tables/Fig.8–17、同机制，题名加 Fast；InstaFlow [v2](https://arxiv.org/abs/2309.06380v2) 增代码/权重链接、摘要机制不变，未发现对 transport/一拍蒸馏采用产生差异；AdaDim [v2](https://arxiv.org/html/2309.15531v2) 的原设计不重收，但正文新增 Fig.7 与 Appendix D kernel 对照，入选窄审。Tandem Transformers [v2](https://arxiv.org/abs/2402.08644v2) 机制/摘要/篇幅无实质变更信号；AGFSync [v2](https://arxiv.org/abs/2403.13352v2) 精确题摘与 v1 相同、未见重要修改标记；[ReAct Meets ActRe v2](https://arxiv.org/html/2403.14589v2) 重排标题与用词没有改变自训练审阅重点。其余实质变更见 §4。
- [Temp-LoRA `2401.11504v2`](https://arxiv.org/abs/2401.11504v2) 当前官方历史明确 v2 withdrawn。即便摘要中算力/延迟数变化也不采用、不评分、不进 Books；不把后来的再公开版本拉回本日。另一类更早版本的 current comments 通常只标后来发表；以其当日精确 abs 及榜面为准。
- 发现行、候选和证据分别计数；正文只报可核对的候选家族计数。未进入本记录的无关宽榜尾项没有逐一关闭回执。
