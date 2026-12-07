# 2025-02-22 Daily — 原始发现与筛选

- 窗口：北京时间 `2025-02-21`；执行于 `2026-12-02`（UTC+08:00）。只使用每日源与实际触发的定点证据，独立于别日及 Weekly。
- [arXiv 官方 cs/new 的同时代存档](https://web.archive.org/web/20250222000517id_/https://arxiv.org/list/cs/new) 的 header 是 `Friday, 21 February 2025`，关闭位置为页面三组自然终点：New 459 / Cross 54 / Replacement 295。留存原件的 SHA-256 为 `aeb7652e754d62060a933da1cab9349e789f39cc1ae7bba2b3e26a938d7db35a`。存档捕获时间不是论文公开秒数；结合[当时公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，公告对应周四美东晚、周五北京时间。原始 459/54/295 是宽目录而非候选数或逐项任务。
- `New` 的 arXiv v1、`Cross` 的跨列及 `Replacement` 的 exact-vN 分开，跨分类以 arXiv ID 去重。v1 公告不以提交时间取代；机构页、GitHub 日期只支持其对应事件。候选当前官方 abs 的 submission history/comments/journal-ref 已核有无撤回/勘误或实质修订信号；报告只用相关精确版本。例如 `2502.14420v2` 提交在 02-21 07:28 UTC，不是本次公告里的 v1，也不以该值猜另一版本公开日。
- 腾讯混元整源及明确关联/不可隔离材料、指定 Google/OpenReview 家族按用户授权隔离；不搜其恢复镜像，不将腾讯其他部门自动归于混元。AI for Science 暂缓，安全信号只看可分离防御命题，不复现、不保留可操作攻击方法。

## arXiv 主题检索口径

直接从同一官方公告的题名、分类和可见摘要检索，不把整个 cs.CL/AI 或任意大表当逐项关闭任务。以下为实际主题组与使用的检索词/同义线索，追加浏览紧贴语言/训练/多模态和系统分类的异常标题，终点为对应公告小组尾：

| 分类 | 主题与筛选入口 |
| --- | --- |
| cs.CL / cs.LG | large language/foundation model、in-context learning、attention head、tokenizer/byte、mixture-of-experts、conditional compute、training dynamics、preference/data selection、DPO/LoRA、model distillation/editing/unlearning、long-context、scaling law |
| cs.AI / cs.IR / cs.MA | RAG、模型与检索、evidence attribution、memory、reasoning/test-time scaling、tool use/calling、agent，含 trajectory calibration、planning、workflow、compound system、credit re-assignment |
| cs.CV / cs.RO | vision-language、multimodal foundation、diffusion transformer、图/视频/音频生成、world model/latent dynamics、VLA、视觉 token、高层状态与低层控制区分 |
| cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | 并行训练、inference serving、prefill/KV cache、speculative decoding、kernel/TP/PP、GPU cache/communication、quantization；另人工看此组标题定位架构、运行优化及泛领域排除 |

宽匹配只为查漏：先切到上表分类，检索主题词标题和“摘要有主题且题名指向模型/训练/推理/Agent”的情况；再用上表的独立同义词和背景机制补查标题（如 fine-tuning、adapter、length extrapolation、evidence、humanoid、parallel/compresser）；最后通过完整题摘判断真实增量，不以正则决定准入。

已收录的逐项正例和确切原件见 [日报 §3–4](../../22/README.md#3-候选与判断)，不重复抄论文内容。额外需要解释的筛选分流如下；范围外和明确不贡献者不再单独恢复精确发表时刻。

| 本窗原公告条目 | 分流与依据 |
| --- | --- |
| New `2502.14000 / 14321 / 14743 / 14796` | 交互/Petri net 抽象、沟通中心综述、多代理应用综述和 IR 观点，未报告新运行时失效或机制证据 |
| New `2502.14005 / 14044 / 14352 / 14380` | 布局指令与输出编码只证受限布局任务，不泛化 tokenizer；视觉合成数据只评既定专家分类属性；AMR 自然语言化等属于任务表示适配；affinity/diversity 主要关联展示，未单独改变示例采样原则 |
| New `2502.14064 / 14080 / 14275 / 14614 / 14860`、cross `2502.13982 / 13983 / 13990 / 14584 / 14807` | 专域医学影像、医学问答/诊断、教育界面或遥感等场景；使用语言/视觉骨干未建立受控通用系统命题，疾病/科学研究暂缓 |
| New `2502.14102 / 14112 / 14137 / 14200 / 14205 / 14271 / 14662 / 14682` | 一般约束优化、多主体/联邦学习、推荐、特定问答助手或 Text-to-SQL 输入模板；没有面向 ROADMAP 的机制增量 |
| New `2502.14143` | 多主体风险分类是综述/治理组织线索，保留不适于正面因果的范围说明，不把风险类目当可复验新安全机制 |
| New `2502.14187 / 14272 / 14289 / 14643 / 14645` | 区分已知 KTO 接受单条反馈 vs DPO 需要 pair（重分配数据下另法不能跑不构成同人口胜出）；listwise 蒸馏、用属性向量做解码引导、均匀参考/平均 logprob 接合现有 margin、跨语言编辑任务微调是各自的局部设置，不用排行榜或单一实现命名当新机制 |
| New `2502.14282 / 14563 / 14693` | GUI 固定角色和感知件在 25 个流程的联合结果，不单独支持新的多 Agent 调度/恢复权限；任务 DAG 与已有物理调度仍未合证；AutoML MCTS 的 judge/rollout 混分主要给既有搜索局部策略，不证独立新的执行合同 |
| New `2502.14254 / 14496 / 14565 / 14791 / 14795` | 导航对齐的已有地图/ego proxy、团队信用模型得分、同类自验证课程、词义占位元训练、humanoid 视觉接驳为特定评价分支；未推广为持久记忆、稳定跨环境因果或本体普适 |
| New `2502.14204 / 14400 / 14409 / 14427 / 14482 / 14538 / 14854` | 局部解码 reward、hard negative、长文归因合成、token Mahalanobis score、PEFT 初始化与扰动、文本压缩造数：留作邻近方案；对项目问题目前仅能支持其已设分布/标注和局部训练管线，不采用比较图的排名作为机制证据 |
| New `2502.14076 / 14220 / 14320 / 14419 / 14691` | 边缘碳强度、一般地址转换、Serverless、存储及 GPU 模拟器并行。模拟器确定性加速不等端到端 LLM kernel 改善 |
| New `2502.13996 / 14285 / 14307 / 14558`；Replacement `2502.09723 / 2407.18213v4` | 论文把危险评测/能力生成、提取、攻击发现或绕过作为主体，或实质修订的中心证据无法从攻防操作隔离。只核可分离防御，不能以这组实验授予拦截保证或重现风险；本次不采用、不进 Books，不展开方法、代码或 payload |
| New `2502.14202 / 14628` | 有防御信号：可将模型不主动告警或显示顺序敏感性当风险提示；不以带攻击复现的主体、绕过方法或其性能为项目证据。在没有额外独立、有同协议适用条件的防御机制前不采用其处方 |
| New `2502.14010` | 通过首批机制筛选，但同题 ICLR 早稿日期有未决；本报告 §5 隔离，不当作当窗首发。无具体日期线索的其他项目不建无限查找队列 |

### Replacement 停止点

- 实质更新已入选 `2405.16406v4`、`2407.10490v3`、`2412.12706v2`；只读本次差异，明确对照旧版位置，不重计首发或新分。 `2407.18213v4` 的作者说明与实验章节确有新增，但分规模的中心进展与攻防实验绑定，本窗不采用。
- 查 `2408.04323v2/v1` 的 vLLM/SCOOT 配置实验及 camera-ready 格式，未见新的配置选择原则；`2410.04468v4/v3` 的 ICL 分段附录表已有，标题/图注文字改写不另记机制；`2412.17560v3/v2`、`2502.02007v2/v1`、`2502.00883v4/v3`、`2502.13019v2/v1`、`2502.13922v2/v1` 的方法/实验提纲及官方版本说明未见触发实质复审的信号；`2502.13251v2/v1` 新增致谢、`2502.11537v2/v1` 重写题名摘要与定位，保原方法和评价。
- `2501.08156v4/v3` 更换附录示例不形成新的 faithful claim；`2502.11844v2` 只处理作者页上的防御性评估信号，未见必要的独立安全修订，无攻击复现；`2502.12272v2` 公告与 abs 提供身份和题摘，HTML 未提供两早期版本，题摘未见新增命题，无证据把版本号当实质更新。当前 tab 上更晚的修订不算本窗事件。

## 机构目录、日期停止点和特定触发

- OpenAI：查官方 Research Index/News research 与官方域名 `after:2025-02-18 before:2025-02-25` 的模型技术/评估补检；用 [SWE-Lancer 02-18](https://openai.com/index/swe-lancer/)、[Deep Research 02-25 更新](https://openai.com/index/introducing-deep-research/)、[GPT-4.5 02-27 系统卡](https://cdn.openai.com/gpt-4-5-system-card-2272025.pdf) 验邻接命中，排除产品/访问变化。官网当前索引首屏非历史全集。
- Anthropic：Research 与同域名限 Feb 18–25 的 research/Claude 定点；[Constitutional Classifiers 02-03](https://www.anthropic.com/news/constitutional-classifiers)、[Claude 3.7 02-24](https://www.anthropic.com/news/claude-3-7-sonnet) 不前移。只定位官方日期，无需展开安全方法。
- Google：历史 [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 含 Feb 20 与 Mar 11，Blog 第 8 页 2024-12～2025-03，Google Research Pubs 加官方域 Feb 19–23 模型训练、推理、多模态补检；[Delta Variances](https://deepmind.google/research/publications/112791/) 原件标 02-20，且所述实证以天气仿真为例；不读暂停的指定家族。
- Meta：官方 FAIR Research/Blog、官方域 Feb 18–25 模型和系统补检，[02-07 FAIR](https://ai.meta.com/blog/machine-intelligence-research-new-models) 非本窗；PLDM、MLGym、SpinQuant v4 皆以 arXiv 家族归并。MLGym 定点核 [PR base README](https://raw.githubusercontent.com/facebookresearch/MLGym/aa16a477fcb01f21a08150e0f5cc23130a9a4c3b/README.md)；PR `#1` 创建于 `2025-02-19T23:28:13Z` 已指向同家族的窗前 artifact，但该 base README 不含当窗论文的 AUP 与实验表，论文实证才是本窗新增。其 HTML 前页动态生成的 `date` 脚注不是 2025 arXiv New 的公告字段。
- Qwen：官方 [Qwen Blog](https://qwenlm.github.io/blog/) 与 `after:2025-02-18 before:2025-02-25 site:qwenlm.github.io` 线索、团队原发与使用 Qwen 的第三方论文分开；此搜索结果未定位当窗技术正文，不把当前目录首屏作完整快照。
- DeepSeek： [官方作者 Day 0](https://www.linkedin.com/posts/deepseek-ai_opensourceweek-activity-7298555208266043393-bYNT) 明说五个仓是未来发布；只计有界当窗检查，不计候选、不因为知道后来的开源内容而预先触发扫描 DeepEP/DeepGEMM。使用 DeepSeek 模型的第三方 paper/release 仍归其发布者。
- Moonshot：当前 Kimi Platform Blog 抓到入口而非可判读的旧月文档清单；GitHub org repos 一页查询（`per_page=100`）与官方域 Feb 19–23 关键词锁定 [MoBA](https://github.com/MoonshotAI/MoBA) 该仓 `created_at=2025-02-17T13:27:30Z` 和 [Moonlight](https://github.com/MoonshotAI/Moonlight) `2025-02-22T15:58:54Z`，作为路径边界而非正文公开日期。两者没有当窗新一手正文线索。
- 腾讯混元未请求，亦无代搜镜像。
- Z.ai：智谱 Research 首查，补 Z.ai release notes、zai-org/THUDM 官方域与 GitHub（Feb 19–23 模型/系统相关词）；现站/现 API 不能完整回溯时段，未用无命中判断当日没有发布。第三方采用 GLM 不等智谱原件。
- Seed：官方 Research、Public Papers；2025 论文 JSON [页 60](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=60&order_desc=true) 与 [页 80](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=80&order_desc=true)，[博客页 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=20&order_desc=true)，带 `x-tt-locale: US` 皆 200。论文两页相邻 `ArticleMeta.ID 219 → 202`，`PublishDate=1740412800000 → 1739721600000`，北京 02-25 → 02-17；博客的 `2455 → 2439` 为 `1740412800000 → 1739289600000`，北京 02-25 → 02-12。此官方目录无当窗著录，字段不证明这些其他文章首发在目录时刻。
- ERNIE：[中文技术博客](https://ernie.baidu.com/blog/zh/)、PaddlePaddle/ERNIE 原仓与官方域 Feb 18–26 相关词；[4.5 技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 标 2025-06-29、官方技术博客开源 6 月 30 日，不将后发内容回填 2 月。必要的当月历史博客清单未提供。
- 小米 MiMo：现官方 [MiMo 项目](https://github.com/XiaomiMiMo/MiMo) 记录仓 `createdAt=2025-04-26T09:31:17Z`，历史公开起点为 4 月的项目，早于该时段的目录不得逆向假定。
- MiniMax：中/英 Blog、作者技术公告按 02-18～25 检索，具名 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 原发 01-15；[Image-01](https://www.minimax.io/news/image-01) 02-28。当前 Agent Blog 非 2 月首发档案，不从当前功能推回技术事件。
- vLLM：定点核 [v0.7.3](https://github.com/vllm-project/vllm/releases/tag/v0.7.3)、[精确 release metadata](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.7.3) 和 [#10235](https://github.com/vllm-project/vllm/pull/10235)、[#12755](https://github.com/vllm-project/vllm/pull/12755)；时间以 release `published_at`，两 PR 合并已分别为 Feb 14 和 Feb 19 UTC。未扫 Weekly 组/其他 PR。
- MIT HAN Lab：LServe 作者站确切补检引出 [作者 NVFP4 博文](https://hanlab.mit.edu/blog/svdquant-nvfp4)，原标 Feb 21；[项目 release API](https://api.github.com/repos/nunchaku-tech/nunchaku/releases?per_page=100) 的 v0.1.3 是 02-25T18:51:20Z、非本窗 wheel，不假定当日有同版预编译 wheel。另 LServe [项目页](https://hanlab.mit.edu/projects/lserve) 的图像时间是制图线索，不是发布日期；其 [OmniServe 升级 PR #56](https://github.com/mit-han-lab/omniserve/pull/56) 合并 02-21T02:23:45Z，为本窗代码旁证，与文章同家族。
- OpenReview：只检查 `KadOFOsUpQ` 的公开时间（forum browser challenge；官方 API 1/2 note 参数 403；作者页当前著录未证明早期 PDF 对外时点）。没有扩扫 ICLR/ICML 或用户暂停家族；PDF 搜索索引的粗略 relative date 不是其首次匿名披露证据。
