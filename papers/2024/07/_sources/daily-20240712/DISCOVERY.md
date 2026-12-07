# 2024-07-12 Daily：发现与准入记录

- 窗口：北京时间 2024-07-11；执行 2026-12-03（北京时间）。查原公告与精确版本，不用 Catchup、第三方的“Published”标签或既有 Weekly 排候选。
- arXiv 原件：[2024-07-11 01:47:48 UTC 保存的原始 CS new 页](https://web.archive.org/web/20240711014748id_/https://arxiv.org/list/cs/new)，[CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240711&to=20240711&output=json)，digest `N6QVN3V2LBGLQGIIJJDDWGQKQMA6TAVC`。取得的 HTML SHA-256 `e2842430c2a70bef3dc854e3cb4b747764a287b2b8e47e755be6ce0d4fc80cf5`。页头日期 Thursday, 11 July；三段分别 325 New、43 Cross、253 Replacement，均显示全部。这是公告条目数，不是当窗有效候选数。按[公告日程](https://info.arxiv.org/help/availability.html)夏令时纽约 7 月 10 日晚的公告批次在北京时间 7 月 11 日；归属来自原公告与快照日期，不从摘要页的提交日期或快照时刻反推论文精确公开时刻。
- 主题入口：`cs.CL/LG/AI` 内按 `large language model/transformer`、`pretrain/packed sequences/low-rank/DP-SGD/preference`、`long context/RAG/attribution/agent`、`benchmark/leakage/emergence`；`cs.DC/AR/PL/OS/PF` 按 `CPU/GPU/accelerator/kernel/parallel/collective/memory/serving`；`cs.CV/RO` 按 `video/diffusion/multimodal/foundation model/world/action/robot`；`cs.IR/MA` 按检索/记忆/多 Agent。原页内相关标题补读到 New、Cross、Replacement 三段相应主题的尾部；对直接相关或含糊命中读完整题摘，按 arXiv ID 合并跨列，修订比对精确版本；不逐项关闭宽表。
- 未展开的范围：AI for Science 与腾讯混元及不可拆分衍生材料按用户暂停，不计零发现；暂停指定 OpenReview 条目及其替代路径。周频源不扫；OpenDiLoCo 仅定点读与 arXiv 同家族的作者披露。

## 首次材料筛选

拟入选及审阅后取舍以 [日报 §3–4](../../12/README.md#3-候选与判断) 为准。以相同输入/输出合同下可改变的具体判断为准入理由；例如对照模型而非只测 CPU kernel 的总账、区分按词预测与思考求解的评价、把目标帧与实际控制分权。对涉及安全的作品，仅审风险边界和防守结论，不保留攻击流程、模板或可复现细节。

| 原件身份 | 处置和理由 |
| --- | --- |
| [2407.07099v1](https://arxiv.org/html/2407.07099v1) | 初读摘要不把更少路径等同低成本；定点补读 §5/Fig.3 发现同型 A100 的局部总时延对照，覆盖三类实际路径，§6 另有成本–质量和模板反侧。改为候选仅因这份局部实测，不采用同 token 或任意任务普降。 |
| [2407.07313v1](https://arxiv.org/abs/2407.07313v1) | 改的是 Text-to-SQL 的具体语法/执行等价判别。特定语法的假阳/假阴值得保留给 SQL 评估，不足以改变本项目的通用任务、测试 oracle 或执行契约。 |
| [2407.07321v1](https://arxiv.org/abs/2407.07321v1) | NEPA 任务上比较检索和长输入，未将法律/评估文档的数据形态、可检索证据和两种机制分开；不从一个领域基准中采用通用架构选择。 |
| [2407.07325v1](https://arxiv.org/abs/2407.07325v1)、[2407.07577v1](https://arxiv.org/abs/2407.07577v1) | 台球理解和电影角色追踪分别为直接任务做视觉塔或身份条件适配；未建立可迁移的身份与时间表征约束。后者同 Seed 7 月 10 日目录链接，不把索引日期当公告。 |
| [2407.07329v1](https://arxiv.org/abs/2407.07329v1) | GPT-4 的单词/短语完成任务里替换 encoder-based 测量后，判断受提示和情境敏感；不把同质性指标测量问题扩展成一般安全机制。 |
| [2407.07370v1](https://arxiv.org/abs/2407.07370v1) | 1.4B 模型和多教师 recipe，题摘要显示 TruthfulQA/幻觉反侧、模型未发布；没有隔离教师与数据质量，不能判断哪一项改变了蒸馏取舍或外推可靠性。 |
| [2407.07392v1](https://arxiv.org/abs/2407.07392v1)、[2407.07403v1](https://arxiv.org/abs/2407.07403v1) | 安全信号归类：前者不纳入会提高攻击可复现性的内容；后者综述不提供新的独立防守对照；两项均不作正面机制、控制措施或部署安全证据。 |
| [2407.07443](https://arxiv.org/abs/2407.07443)、[2407.07229](https://arxiv.org/abs/2407.07229) | 题名明确的 AI for Science 暂停边界；不读取方法，不参与评分。 |
| [2407.07485v1](https://arxiv.org/abs/2407.07485v1) | 针对 CLIP 类别删除的合成替代样本和选择性更新；观察的是目标类别识别衰退，不是训练记录级遗忘、隐私证明或可验证删除，暂不作为本项目的删除契约增量。 |
| [2407.07531v1](https://arxiv.org/abs/2407.07531v1)、[2407.07778v1](https://arxiv.org/abs/2407.07778v1) | 前者是概念化评价流程，未给可复验的归因对照；后者明示研究动作 API 归纳而非可执行性，模拟器不支持诱导出的 API 数量不等于能力缺口的实测。 |
| [2407.07796v1](https://arxiv.org/abs/2407.07796v1)、[2407.07858v1](https://arxiv.org/abs/2407.07858v1) | 棋类输赢/非法动作及多提示模式不落实到一般执行失败边界；FACTS 是有用的企业 RAG 控制点清单，有限 chatbot 的模型大小–时延结果不识别新增机制或隔离质量、检索和流量。 |
| [2407.07895v1](https://arxiv.org/html/2407.07895v1) | 同家族 [2024-06-16 作者正文](https://llava-vl.github.io/blog/2024-06-16-llava-next-interleave/)已实质公开统一 interleaved format、M4-Instruct 数据、实验和单图 warm-start/混合消融；不在 7 月 11 日重列同一结论。论文拓展的个别 case 和附加基准不改变该准入判断。 |

## 相关 Replacement 核查

- [2305.14864v2](https://arxiv.org/html/2305.14864v2) → [v3](https://arxiv.org/html/2305.14864v3)：保留新对照（同计算预算的层/宽裁剪和不同恢复预算），不作为新的论文家族。
- [2311.05657v2](https://arxiv.org/html/2311.05657v2) → [v3](https://arxiv.org/html/2311.05657v3)：新加混入普通指令后保留通用答题能力的实测；只采该 recipe 的单一基准反侧，不重新采原 Agent 机制。
- [2402.14848v1](https://arxiv.org/html/2402.14848v1) → [v2](https://arxiv.org/html/2402.14848v2)：新 §5/Fig.6 是拟保留的独立判断。
- [2407.01523v1](https://arxiv.org/html/2407.01523v1) → [v2](https://arxiv.org/html/2407.01523v2)：有变化的样本和指标形成测量版本，候选限于修订后评价人口和不能纵向对比的约束。
- [2403.09176v1](https://arxiv.org/html/2403.09176v1) → [v2](https://arxiv.org/html/2403.09176v2)：v2 重新组织 SMoE 设计空间，但核心共享/独占试验 8.20 与 7.12 已在 v1 Table 1/正文；补充展示不重算原结论。[2405.14224v1](https://arxiv.org/html/2405.14224v1) → [v2](https://arxiv.org/html/2405.14224v2) Table 2 同一 860M 模型只增加训练图像见次 319M→480M、FID 2.40→2.21；预算改变的扩展点不是 matched-budget 架构纠错。
- [2404.08698v1](https://arxiv.org/html/2404.08698v1) → [v2](https://arxiv.org/html/2404.08698v2) 致谢；[2404.09465v1](https://arxiv.org/html/2404.09465v1) → [v2](https://arxiv.org/html/2404.09465v2) 指标方向排版；[2407.07053v1](https://arxiv.org/html/2407.07053v1) → [v2](https://arxiv.org/html/2407.07053v2) 文本差只见版本头；[2407.07061v1](https://arxiv.org/html/2407.07061v1) → [v2](https://arxiv.org/html/2407.07061v2) 署名/术语与相关工作，基准任务或控制机制未变。SBoRA [2407.05413v2](https://arxiv.org/html/2407.05413v2) 相对 v1 多背景和稀疏更新解释，方法与对照未变；Entropy Law [2407.06645v2](https://arxiv.org/html/2407.06645v2) 补引相邻工作与讨论，不另采压缩比定律。
- 安全相关修订：[2405.15984v1](https://arxiv.org/html/2405.15984v1) → [v2](https://arxiv.org/html/2405.15984v2) 仅作者脚注调整；[2406.11757v1](https://arxiv.org/html/2406.11757v1) → [v2](https://arxiv.org/html/2406.11757v2) 补人评可负担范围/参与设置及致谢，未改变防守有效性、受测模型边界或对照。

## 日级第一方与按需入口

| 入口 | 实际停止点 |
| --- | --- |
| OpenAI、Qwen | [OpenAI RSS](https://openai.com/news/rss.xml) 在窗口近邻为北京 7 月 10 日与 17 日；[Qwen RSS](https://qwenlm.github.io/blog/index.xml) 对应 6 月 7 日及 8 月 8 日。RSS 为日期路标，不声明未列历史公告不存在。 |
| Anthropic | [官方 newsroom](https://www.anthropic.com/news) 的 7 月 9/11/16 日附近项目。7 月 11 日条目关联 [Claude 3 Haiku Bedrock preview 作者页](https://claude.com/resources/articles/fine-tune-claude-3-haiku)（迁移稿展示 Jul 10）；实际增量为指定地域的 preview 与封装后的自定义模型能力，未披露新训练机制、受控预算或比较，日期口径不影响排除。不将 preview 写成 GA。 |
| Google | [Research July archive](https://research.google/blog/2024/07/) 月档与 [DeepMind News 第 9 页](https://deepmind.google/blog/page/9/) July 2024 入口，定点关联日内 arXiv 作者正文，处理 PaliGemma、Mobility VLA、4DiM、DP 和 ReLU 研究；[PaliGemma 5 月发布](https://developers.googleblog.com/en/gemma-family-and-toolkit-expansion-io-2024/)与本日技术报告不同事件。 |
| Meta | [FAIR 6 月 18 日](https://ai.meta.com/blog/meta-fair-research-new-releases/)、[7 月 23 日 Llama 3 报告](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)及官方 Research 域的 7 月 11 日定点查询；机构旧目录不能穷尽。 |
| DeepSeek、Moonshot/Kimi | [DeepSeek 官方 API updates](https://api-docs.deepseek.com/updates/) July 25 邻界及 [GitHub 组织](https://github.com/deepseek-ai) 的现存项目；[Kimi 更新日志](https://platform.kimi.com/blog/posts/changelog) 7 月 1/10/31 日日期标题，与 [MoonshotAI 组织](https://github.com/MoonshotAI) 现存项目回指；未到当窗可证首公开的技术正文。 |
| Z.ai | [智谱 Research](https://www.zhipuai.cn/zh/research) 与官方站点 7 月 11 日定点，[新闻 110](https://www.zhipuai.cn/en/news/110)是 ICLR 旧分享和外部媒体介绍，不是 GLM-4 当天新机制；[新闻 108](https://www.zhipuai.cn/en/news/108)为近邻 7 月 10 日。 |
| Seed | 官方接口 `/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0/20/40&order_desc=true`（`x-tt-locale: US`），最后 `has_more=false`，页 20 中 7 月 29 和 7 月 10 附近三个 arXiv ID：2407.07577、2407.07895、2407.04675。前两项与原公告/早稿去重；最后一项是既有语音技术报告的目录回指，不因 Seed 日期重定 arXiv 归属。技术 Blog `article_type=2` 当前可见条目到 10 月 11；后页没有恢复出可用条目，不把目录总数视作旧发布完整覆盖。 |
| 百度、MiMo、MiniMax | [文心现存官方更新文档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 七月节点与已知历史主页；[MiMo 首代官方项目](https://github.com/XiaomiMiMo/MiMo)为 2025 年以后，不适用；MiniMax 英中技术 Blog 当前列表与[2024-08-31 官方新闻](https://www.minimax.io/news/3-billion-interactions)仅作边界，旧技术目录不能补齐。 |
| USENIX | [OSDI](https://www.usenix.org/conference/osdi24/technical-sessions)、[ATC](https://www.usenix.org/conference/atc24/technical-sessions) 的日程及 LLM serving/内存/系统切片。两页明确标注会议当地 7 月 10 日整批开放，7 月 11 日现场报告不是第二次公开。[DistServe](https://arxiv.org/abs/2401.09670)、[ServerlessLLM](https://arxiv.org/abs/2401.14351)、[VTC/Fairness](https://arxiv.org/abs/2401.00588)、[CachedAttention](https://arxiv.org/abs/2403.19708)、[Quant-LLM/FP6-LLM](https://arxiv.org/abs/2401.14112) 均有既有同核心作者正文；不作本日候选。若确有只在该轮公开的独立报告，须有原始日期证据，非以当地开幕日代填北京时间。 |
| Prime Intellect | [OpenDiLoCo 作者发布](https://www.primeintellect.ai/blog/opendiloco) Jul 11，与 2407.07852 内容和实验为同一原件家族；只深查此条，不扫描周频入口。 |
| Patronus AI | [署名官方发布](https://www.prnewswire.com/news-releases/patronus-ai-launches-lynx-state-of-the-art-open-source-hallucination-detection-model-302194659.html) 的 Jul 11 09:00 ET 对应 2024-07-11 北京时间；核 Lynx 模型权重和 HaluBench 数据公开为产品/数据事件。该公告不足以验收评分器细节、比较人群和污染，后续论文的技术证据不回填此日；不评分。 |

有界的日期和来源完整性限制与重开条件见[日报 §5](../../12/README.md#5-缺口与下一步)。
