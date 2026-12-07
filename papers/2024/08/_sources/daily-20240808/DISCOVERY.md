# 来源发现 — Daily 2024-08-08

窗口：北京时间 2024-08-07；执行日期：2026-12-03（UTC+08:00）。不读 Weekly、Catchup 或其他日期的选题，不恢复用户暂停的入口。

## arXiv：原公告、筛选范围与停止点

- [Internet Archive 回放的官方 cs/new](https://web.archive.org/web/20240807013344id_/https://arxiv.org/list/cs/new)的原件标题明确为 Wednesday, 7 August 2024，末页一次列出 New 277、Cross 32、Replacement 225。Wayback 记录 `20240807013344` 是捕获时间，不是任一论文实际公开时刻。按 arXiv 官方榜及当时 EDT 公告日期归属到北京时间 08-07；论文 abs 页的提交/改稿日期只用于身份和精确版，不作首发日期替代。若作者更早公开同核心内容，优先处理早发。
- 在已恢复页面以 New/Cross/Replacement 分开，并仅保留 cs.CL/LG/DC/AI、cs.CV/RO、cs.AR/PL、cs.OS/PF、cs.IR/MA 的主题窗口。语言模型、in-context、Bayesian inference、test-time compute、MoE、低秩/压缩/量化、分布式/并行/GPU/架构/推理/运行时、长上下文、视觉语言/多模态/生成/视频、world model/具身/模仿/控制、工具/规划/Agent/RAG/检索/向量写入、反馈/偏好/评估作为首轮词族，同义题名补验如 `shift invariance`、`Data Checklist`、`skill integration`、`latent consistency`、`DFA learning` 和 `multi-image`。关键词和分类只找线索，再读安全相关范围内的完整题摘；明显领域应用以题名/用途先收窄。这不是扫完 534 个逐项证据任务。
- arXiv 身份按 ID 合并 New/Cross；03307 的主分类不在日常扫描表，但 Cross 带 cs.LG，交换性语言建模贡献直接相关；只定点读其同一 v1。入选首发家族均对应原榜 New 或 Cross 和 v1。对入选/有信号材料轻查当前官方 abs 纠错、撤回、版本说明；后续版本不倒填本窗。修订只针对摘要显示可能改设计、日期或对照的主题；查本窗精确版本和前版的相应方法、表、报告限制，不把全部 225 条变成待办。最后一轮停在主题边界查漏、具名早发及明显更改的版本核对，覆盖非全学科召回。
- 03281 StructEval 在本窗 New 为 v1；其 v2 是 08-07 01:00:55 UTC 提交，但见次日 08-08 官方快照的 Replacement，只定点核身份归属，不提前审后续事件。

## 机构与定点线索

| 来源 | 查询/停止依据 |
| --- | --- |
| OpenAI | [RSS](https://openai.com/news/rss.xml) `pubDate`：Structured Outputs 08-06 10:00 GMT = 08-06 18:00 北京；[Rakuten](https://openai.com/index/rakuten-2024/) 08-07 16:00 GMT = 08-08 00:00 北京（且为应用案例）；[System Card](https://openai.com/index/gpt-4o-system-card/) 08-08 00:00 GMT = 08-08 08:00 北京。只查 URL、日期和相邻事件。 |
| Anthropic | [Research](https://www.anthropic.com/research)与[官方新闻日期段](https://www.anthropic.com/news?subjects=alignment)核 08-01、08-08、08-14 邻接；补站点/2024-08-05～09/模型、训练与 Agent，未定位 08-07 相关技术报告。 |
| Google / DeepMind | [Research Blog 2024-08 根目录](https://research.google/blog/2024/08/)到月底；[DeepMind publications](https://deepmind.google/research/publications/)用 Snell、Scaling LLM Test-Time Compute 精确身份定点补检, Google Research 用 CoverBench 定点，原件使用 arXiv，不把搜索或目录收录日视为首发。 |
| Meta / FAIR | [Research](https://ai.meta.com/research/)和官方站点 08-05～09 模型/多模态/语言模型研究；定点核 Meta 共著 03160 论文与 MoMa 21770 修订，不扫现行 FAIR 全目录。 |
| Qwen | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 8 月段至 08-29，Qwen2-Math `Thu, 08 Aug 2024 00:00:00 +0800`；不是 8 月 7 日。 |
| DeepSeek | [官方历史日志](https://api-docs.deepseek.com/zh-cn/updates/) 08-02 硬盘缓存到 09-05 V2.5 栏，无本窗说明；[GitHub 厂商组织](https://github.com/deepseek-ai) 只补模型与缓存技术的具名原件，无新增。 |
| Moonshot | [官方 changelog](https://platform.kimi.com/blog/posts/changelog) 07-01 公测、07-10 文档/开放、07-31 管理功能、08-28 归档含降低存储费，[组织](https://github.com/MoonshotAI)只限相关 release；[08-07 同步报道](https://www.cls.cn/detail/1756714)仅辅助定位调价生效，未找到独立官方当天价单存档，不用它证明新的复用机制或性能。 |
| Hunyuan | 按暂停范围不访问；不以其他不可分割入口换取。 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)和 [zai-org](https://github.com/zai-org)定点查 2024/08/07 前后、GLM / 模型架构、多模态与系统效率，无可定位的独立窗内事件；不能证明现行集合完全覆盖当时记录。 |
| ByteDance Seed | 官方 Research 及 [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)页标 0/20/40，`has_more=false`，可见 19/18/10 条，目录的总数字段 52 不当作可见独立条目数。日期实际跨 01-19～12-19，目标日邻段在页标 20；[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)页标 0/20 到终页，仅可见 10 月、12 月条目。中文 `x-tt-locale: CN` 的尝试未恢复额外历史条目。LLaVA 作者工程优先核早发，不靠厂商现行目录日期。 |
| Baidu | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[API 发布记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年段与[项目仓库](https://github.com/PaddlePaddle/ERNIE)题域补检。未发现本窗文心训练/推理增量；搜索到的同月日“Qwen3”一组为 2025 栏，排除。 |
| Xiaomi MiMo | [官方站点](https://mimo.xiaomi.com/)与[组织](https://github.com/XiaomiMiMo)限定 MiMo 技术，系列在目标窗口不适用。 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[abab 6.5](https://www.minimax.io/news/abab65-series)（04-17）和[伙伴日](https://www.minimax.io/news/3-billion-interactions)（08-31）边界；精确日站点查询仅有窗外技术结果，未把后来研发回顾当日发布。 |
| OpenReview / CoLLAs（具名早稿） | 不访问用户明确暂停的 OpenReview 条目及替代；03219 只核[会议方条目](https://lifelong-ml.cc/Conferences/2024/acceptedpapersandvideos/conf-2024-22)、[会议日期](https://research.tue.nl/nl/publications/learning-to-learn-without-forgetting-using-attention/)与[后出的 PMLR 版本](https://proceedings.mlr.press/v274/vettoruzzo25a.html)的标题、身份和日期，不以会期假定全文已公开。不扫描任何 OpenReview 会议队列、审稿或其他来源分组。 |

## 首发归属与代表性排除

| 材料 | 去重／排除依据 |
| --- | --- |
| [2408.03326v1](https://arxiv.org/html/2408.03326v1) LLaVA-OneVision | [更早作者页面](https://llava-vl.github.io/blog/2024-08-05-llava-onevision/)和[官方数据 08-05 上传历史](https://huggingface.co/datasets/lmms-lab/LLaVA-OneVision-Data/commits/main?p=2)已公开统一架构、表示策略、跨场景表现及模型 artifact；v1 §3.2/§5/§7 给方程、配方和展示位置，但早版详细视觉消融另见之前的报告，对同一模型未确定有独立新增设计反证，不把 arXiv 投递重报首发。 |
| [2408.02854](https://arxiv.org/abs/2408.02854) RAG taxonomy / [2408.03130](https://arxiv.org/abs/2408.03130) inference overview | 业务 RAG 分类与优化技术概览各有定位，但不能形成新增机制、可比成本边界或新反证。 |
| [2408.02920](https://arxiv.org/abs/2408.02920) Agent taxonomy / [2408.03047](https://arxiv.org/abs/2408.03047) OpenOmni | 一个主要给设计选项和决策分类，另一个将 ASR、情绪检测、RAG 等既有模块配置成开源试验管线；题摘未给足使实际状态切换或时延配置结论改变的实证，不把组件集成当新执行原语。 |
| [2408.02793](https://arxiv.org/abs/2408.02793) HLS / [2408.02926](https://arxiv.org/abs/2408.02926) cloud scheduling / [2408.02911](https://arxiv.org/abs/2408.02911) NVPC | HLS 是 LLM 做通用 RTL 任务，不是 LLM 执行 kernel；调度对象是一般云工作流，NVM page cache 是普通 OS 文件 I/O，不具名 LLM 运行时外推。 |
| [2408.02680](https://arxiv.org/abs/2408.02680) recording rig / [2408.02930](https://arxiv.org/abs/2408.02930) Big World Simulator | 前者原型只验证传感记录、尚未训练新基础模型；后者是研究挑战而非已支持的状态和环境设计。 |
| [2408.03172](https://arxiv.org/abs/2408.03172) Marathi PEFT / [2408.02976](https://arxiv.org/abs/2408.02976) EmpRL | 前者比较在分类任务中的直接迁用；后者用预先定义的同理心奖励结合 T5/PPO，局部任务得分不构成新的优化、采样或可靠性机制。 |
| [2408.02901](https://arxiv.org/abs/2408.02901) Lighthouse / [2408.03274](https://arxiv.org/abs/2408.03274) Compress and Compare | 统一已有视频定位实现，或提供压缩 lineage 可视化和专家案例反馈；未确立可复用的新运行机制、质量—时延前沿或缩短诊断耗时的对照。 |
| [2408.02784](https://arxiv.org/abs/2408.02784) LLM economicus / [2408.03074](https://arxiv.org/abs/2408.03074) pragmatic reasoning review | 特定经济实验的局部人类对照，或领域测试分类；不把结果当通用机制。 |
| [2408.03223](https://arxiv.org/abs/2408.03223) streaming CNN / [2408.02949](https://arxiv.org/abs/2408.02949) few-shot scooping | 通用 CNN 窗口重用缺本项目模型链的实证，且应用范围不扩入；太空采样为专用视觉控制和高斯过程元学习，非 VLA/基础模型机制。 |
| 领域医学、科学用途或涉及攻击/滥用的材料 | 仅窗口与范围识别，不复述方法、不打开必要之外的内容；AI for Science 与暂停项不转作平台/Agent 的替代扫描。 |

未入选的显然贡献不足/范围外项到判断即停，未反查与处置无关的首公开日。

## 本窗 Replacement：负证据和停止位置

重要修订以日报对应证据段作为唯一采用记录：2306.10512v3、2401.10660v2、2402.04492v2、2404.03623v2、2407.17379v2。

- [2406.11342](https://arxiv.org/abs/2406.11342) KAOS：本窗 Replacement v2；当前官方已撤回，删除采用链，不评分、不把撤回当原件缺口。
- [2310.03720v3](https://arxiv.org/html/2310.03720v3) SteP：正文和实验附录重编、表 1–5 仍是既有 WebArena/MiniWoB 等路径及对照，未见策略栈状态/持久化或评测对照改判证据；只保留 v3 归档。相近的 [2403.14972v2](https://arxiv.org/html/2403.14972v2) BDoG 对照正文变化大但共用原实验和置信条件；附录加实现/超参说明而非新机制证据。
- [2402.15745v2](https://arxiv.org/html/2402.15745v2) GAOKAO-MM 重写方法、附录说明但保留基准和模型对照；[2402.15821v2](https://arxiv.org/html/2402.15821v2) delegation games 比较 welfare 符号、图 2 和理论讨论，框架与主要帕累托结论没有新增 LLM 执行证据。两者不因文本 diff 大而入选。
- [2404.01197v2](https://arxiv.org/html/2404.01197v2) SPRIGHT 延续已有 444-image 空间微调与基准，改题名/表顺序和约束披露，不将相同收益重算；基线与微调 FID 的 CFG 不同，不采归因。 [2405.20089v2](https://arxiv.org/html/2405.20089v2) translation paradox 已有 OPUS 和共享的 WMT / 译体 / 文档压力对照，更新引用及阐述，非新训练数据 trade-off。
- [2407.15488v3](https://arxiv.org/html/2407.15488v3) DiffX 比较 §5/T1–T3 的重命名和编辑（含 MP-VAE/DP-VAE），实际跨模态重建对照仍在；[2408.00655v3](https://arxiv.org/html/2408.00655v3) SentenceVAE 对照四表、OPT 工作点与披露，延续同主张，未补同质量 serving 比较。
- 2406.02265v3 retrieval robustness、2406.04485v3 GenAI Arena、2407.02514v3 LOGIC-LM++、2407.04221v2 Autoverse、2407.10805v3 ToG2、2407.20171v2 DIVA、2407.21276v2 Knowledge Pyramid、2407.21770v2 MoMa、2408.02336v2 EIVLG：定点对照精确版本的首项核心叙述、实验或作者版史（MoMa 明写 v2 改 related work）；页码/笔误/关联工作不构成新证据。2404.01869v2 和 2408.02085v2 保持综述贡献；2408.00998v2 FBSDiff 的同机制与主要编辑图对照未改判。不因后续不同日期版本存在而重开。
