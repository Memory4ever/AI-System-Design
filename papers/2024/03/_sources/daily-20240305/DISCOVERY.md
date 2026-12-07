# 2024-03-05 Daily：原始来源与筛选停点

接力 `ASD-DAILY-2024-0304-RELAY`。核查于 2026-12-03 07:02～07:17 CST；窗口只含北京时间 2024-03-04，相当于 `[2024-03-03T16:00:00Z, 2024-03-04T16:00:00Z)`。日期级官方公告保留原日期，不补造时刻。未扫描每周组、arXiv Catchup、AI for Science、已暂停腾讯混元或用户暂停的 OpenReview 指定条目。可追溯候选与实际证据结论只维护在[日报正文](../../05/README.md)。

## arXiv

- 原件为 [arXiv 官方 cs/new 的历史回放](https://web.archive.org/web/20240304154733id_/https://arxiv.org/list/cs/new)；回放时间 `20240304154733`、源记录 digest `KBVKT7OSAVTAOWXKSBUYJV6CCW4X34WW`、本次 HTTP body SHA-256 `883f22df0f67054cfecf154683ce1143a0451ab165f790708706164c1c381165`。不是当前列表、RSS 订阅收到日期或提交检索。正文写明 “announced Mon, 4 Mar 24”；New 1–308、Cross-list 309–349、Replacement 350–563；页计总数 563，1–563 全在一页、显示上限 2000，停于下一个“无后页”边界；本日未用 Catchup。
- 在这份公告按 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的原主/交叉分类过滤，并在题目与完整摘要中以多组主题匹配线索：`language model/LLM/foundation model/transformer/tokenizer/RoPE/pretraining/attention`；`multimodal/vision-language/video understanding/video generation/world model/action-conditioned/diffusion`；`inference/distributed training/parallelism/quantization/accelerator/kernel/decoder`；`agent/retrieval-augmented/reasoning/evaluation/activation patch`。同义检索只是线索，没有将匹配或整个列表逐条变成审阅队列。人工标题邻域补检包括 100 号矩阵加速器数值测试（没有模型名称）、153 号 disentanglement 反例和 AR/CV 相邻主题；目标候选和边界材料读完整题摘，局部义项不明再看方法/对照。一个 arXiv ID 只算一个家族，替换不等首发。
- New 段实际入选（原版位置:论文 ID，均核 v1；每篇核心原件和章节在日报）：`25:.00067, 27:.00071, 33:.00092, 48:.00126, 59:.00144, 76:.00180, 83:.00194, 100:.00232, 106:.00249, 148:.00336, 150:.00338, 153:.00352, 161:.00376, 165:.00393, 175:.00409, 182:.00425, 188:.00435, 190:.00437, 205:.00476, 207:.00483, 214:.00504, 222:.00522, 234:.00553, 244:.00570, 249:.00579, 254:.00587, 293:.00696, 303:.00742, 305:.00745, 307:.00758`（共同前缀 `2403`）。另有 Replacement 三项，见下。精确身份、v1 日期与当前 abs 页版本历史/撤稿提示分核；新近版本不倒灌 v1。DeepMind 同日目录的 AtP* 与 FAIR 作者 IWM 不另计，作者机构与列表分类不替贡献判断。301 号 RelatiViT 因具名早稿信号单列恢复，不先入选。
- FTTN 身份补核：[Zenodo 公开测试包](https://zenodo.org/records/10673370)标题、关联论文与 v3 日期 02-19；条目公开的对象是矩阵测试代码 zip，不是论文 PDF。[OSTI 原记录](https://www.osti.gov/api/v1/records/2348994) `publication_date=2024-02-29T00:00:00Z`、`entry_date=2024-05-11T22:05:33Z`，OSTI 正文封面日期 03-01。没有证据说 OSTI 2 月底已经给出可取正文；不混稿面、出版字段、入库和 arXiv 公告。v1 的书面论证、设备结果和矩阵迁移反例与旧 artifact 分开计。
- RelatiViT 首公开补核：[ICLR PDF](https://openreview.net/pdf?id=HgZUcwFhjr)、[ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/hash/9973907a2acfd04f030cd244e6a0fe35-Abstract-Conference.html) 与 [作者项目](https://sites.google.com/view/spatial-relation) 均匹配题名和作者；项目 BibTeX 使用 2023。定点 [论坛](https://openreview.net/forum?id=HgZUcwFhjr)、[revisions](https://openreview.net/revisions?id=HgZUcwFhjr)、[notes](https://api2.openreview.net/notes?id=HgZUcwFhjr)、[edits](https://api2.openreview.net/notes/edits?noteId=HgZUcwFhjr) 得挑战页或空加载，无法恢复实际 publicly readable 的日期，未绕开挑战。只有这个条目触发 OpenReview，不是扫描 ICLR 批次；项目 BibTeX 年份不单独证明首公开。恢复见日报 §5。

### Replacement：具名版本斜切

标题只作查漏；有日期或机制更改信号才取精确版本。对有实质差额疑问的项目，比了最邻近旧版的相应证据，不用后来最新版的文本变化代替 03-04 的 revision。主要结果：

| 公告位置 | 材料及精确版本 | 处置 |
| --- | --- | --- |
| 469 | [SAIE v2](https://arxiv.org/html/2311.08107v2)（对 v1） | 入选修订：新 partner 人评/CoT 可读性测量与边界；框架非首次。 |
| 489 | [GOAT v3](https://arxiv.org/html/2401.01523v3)（对 v2） | 入选修订：4.4/4.6 两种新增控制确实改变 safety 测量选项。 |
| 509 | [OAIF v2](https://arxiv.org/html/2402.04792v2)（对 v1） | 入选修订：增加弱评者—强策略的 §4.7 对照；不重计 OAIF 首发机制。 |
| 434 | [EVE v2](https://arxiv.org/html/2308.11971v2)（对 v1） | 掩码信号、Top-K 专家、modality routing 和原消融早已有；AAAI 版本编辑及新增可视化不隔离不同机制或改变资源结论。 |
| 477、481 | [Attention Buckets v3](https://arxiv.org/html/2312.04455v3)、[LatestEval v3](https://arxiv.org/html/2312.12343v3) | 前者变化在摘要用途/简介，方法与原核心实验不变；后者改污染背景、表述和引用，不把已经提出的动态时窗清洁化重计。 |
| 504、512、521 | [Moral Inconsistencies v3](https://arxiv.org/html/2402.01719v3)、[UFO v4](https://arxiv.org/html/2402.07939v4)、[Neeko v2](https://arxiv.org/html/2402.13717v2) | Moral Inconsistencies 新增指向 SaGE 的前言、未见退出/撤回；UFO 的案例文本更改未改组件/量化对照；Neeko 核心文本无改动。 |
| 526、538、545、563 | [IR-DRO v2](https://arxiv.org/html/2402.14270v2)、[Evaluation Bias v2](https://arxiv.org/html/2402.15987v2)、[Multi-FAct v2](https://arxiv.org/html/2402.18045v2)、[TV-TREES v2](https://arxiv.org/html/2402.19467v2) | IR-DRO 说明了命名/方法动机、同一目标的来源和引用，未改变目标与主要对照；后两评估材料是致谢或非正文实质字段改动；TV-TREES 是摘要措辞，不新发视频推理树。 |
| 529、533、540 | [Names Audit v2](https://arxiv.org/abs/2402.14875v2)、[Instruction-centric Safety](https://arxiv.org/abs/2402.15302)、[DrAttack](https://arxiv.org/abs/2402.16914) | 关注安全信号：姓名偏差原有对照不因仅替换而重计（核精确方法/主题）；后两项通过安全范围筛除，不采用或展开攻击机制，也不从排除推知有效防御。 |

### 排除样本与边界

| 分层 | 原始身份与结论 |
| --- | --- |
| 明确超出阶段范围 | 99 号 [Multimodal ArXiv](https://arxiv.org/abs/2403.00231v1) 的主要贡献是科学论文图文理解数据；314 号 [RiNALMo](https://arxiv.org/abs/2403.00043v1) 属暂缓的科学模型主线。均未进一步深审。 |
| 安全 | 42 号 [LoRA-as-an-Attack](https://arxiv.org/abs/2403.00108v1) 与 130 号 [Adversarial Prompt Searching](https://arxiv.org/abs/2403.00292v1) 只做身份与边界排除，不提取旁路做法或作为正面结论。 |
| 已有技术用例 | 49 号 [Prompting ChatGPT for Translation](https://arxiv.org/abs/2403.00127v1) 的翻译简报/persona 对照没给模型或通用 Agent 执行的新边界；291 号 [NetPlay](https://arxiv.org/html/2403.00690v1) 把预定义技能与事件中断移植到 NetHack，详细描述/反馈限制主要随这一游戏接口变化，未建立对现有规划方法的独立机制差额。 |
| 机制比较后排除 | 23 号 [SEED](https://arxiv.org/html/2403.00046v1) 的错误修复→SFT 分支额外使用参考正确代码、更多生成和局部距离选择；固定可用数据的比较不能区分这些费用与错误反馈独有效果，没看出必须替代同任务普通数据修整的事实，且不同于 150 号的执行判定接口。96 号 [DuSkill](https://arxiv.org/html/2403.00225v1) 分离层次 latent 和引导扩散但证据仅规则专家、人工变化的 Meta-World 子任务和不同可训练预算；不足以改变本项目语言/视觉条件、跨本体、闭环动作契约中的任何选择。[作者机构](https://pure.skku.edu/en/publications/robust-policy-learning-via-offline-skill-diffusion/)还列线下会议 02-20～27、正式出版 03-25，不据此另判全文首公开。 |
| 指标代理 | 178 号 [Rethinking Tokenization v1 PDF](https://arxiv.org/pdf/2403.00417v1) 的 LiB 来源是 [2020 年原机制](https://aclanthology.org/2020.cogalex-1.4/)；v1 主要比较中文/英文语料的 token/type 预算，无匹配模型预训练、语义或 serving 证据说明旧算法在 LLM 中出现新的可配置边界。217 号 [ROME memorization](https://arxiv.org/html/2403.00510v1) 用模型输出先定 memorized 人口再看概率/hidden 特征，没有外部训练成员事实或对错标的独立处理，差异只描述其分组。 |
| 非主线/范围信号 | 2 号 [PreRoutGNN](https://arxiv.org/abs/2403.00012v1) 是另一领域的 EDA timing prediction、不实现 LLM kernel；91 号 [Trustworthy Self-Attention](https://arxiv.org/abs/2403.00211v1) 题目泛化，摘要实为遮挡点光流的专用匹配；233 号 [Imitation Learning Datasets](https://arxiv.org/abs/2403.00550v1) 是脚本 expert 轨迹工具，未变 VLA/大模型数据机制。 |

## 固定机构入口

按日组先开官方入口，再以 `2024-03-03…05`、日期关键词 `March 4 2024/2024-03-04/3月4日` 结合模型/训练/推理/多模态/Agent 做官方域补检，止于具名原件或可见近邻；没有读取当期 2026 内容来证明历史不存在。各机构只限定主题和可追溯条目，不拿搜不到证明全量。

| 来源 | 原件、近邻及停止点 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/) 及模型/训练主题查询，定点核 [Sora 技术原文](https://openai.com/index/video-generation-models-as-world-simulators/) 02-15 和 [03-05 公司公告](https://openai.com/index/openai-elon-musk/)；未见本窗新技术原件。 |
| Anthropic | [Research](https://www.anthropic.com/research)、[Models 新闻](https://www.anthropic.com/news/models) 近邻与 [03-04 Claude 3](https://www.anthropic.com/news/claude-3-family) 首发。原页面模型卡链接经 HTTP 实取 42 页 PDF（SHA-256 `a96214e5d495dec76f6120891233aa97a73386b35b065a6709840b07588ed118`，大小 28,241,567 bytes），阅读限定 §2/5 和模型卡发布边界，不据 PDF 创建日期单独归日。[AWS Sonnet 原文](https://aws.amazon.com/blogs/aws/anthropics-claude-3-sonnet-foundation-model-is-now-available-in-amazon-bedrock/) 为同家族交付证据，不另计。 |
| Google | [DeepMind Publications 第 5 页](https://deepmind.google/research/publications/page/5/) 从 05 月到 02 月早于本窗的条目，AtP* 官方日期 03-04；[Google Research 2024 研究入口](https://research.google/pubs/?year=2024) 及官方域按题旨定点查漏，没有将整年目录排入逐条队列。 |
| Meta | [FAIR](https://ai.meta.com/research/)、[Meta AI Blog 第 8 页历史切片](https://ai.meta.com/blog/?page=8) 限 2/3 月近邻，且看 [IWM 作者原件](https://arxiv.org/html/2403.00504v1) 的 FAIR 归属；机构目录不触发重复家族。 |
| Qwen | [博客第 8 页](https://qwenlm.github.io/page/8/) 内近邻从 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 到 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/)（03-28），不扫后续模型。 |
| DeepSeek | [官网 Research & News](https://www.deepseek.com/en/news/)、[API 更新](https://api-docs.deepseek.com/updates/) 可见早期覆盖有限，以 [DeepSeek-Math](https://github.com/deepseek-ai/DeepSeek-Math) 和原模型技术报告检查模型/训练近邻；记录所见公开出版事实而非 News 首屏空白。 |
| Moonshot | [Kimi Platform Blog](https://platform.kimi.com/blog) 的可提取 2024 早端为 05-29 附近，另查 [MoonshotAI](https://github.com/MoonshotAI) 及 Kimi/Moonshot 官方域限定窗口技术线索；不以近年 changelog 证明早期全量。 |
| 腾讯混元 | [Research](https://hunyuan.tencent.com/research) 留作用户明确恢复后的入口；本次未请求该源及同族补源。 |
| Z.ai | [智谱 Research](https://www.zhipuai.cn/zh/research)、[官方版本记录](https://docs.z.ai/release-notes/new-released)、[组织原项目](https://github.com/zai-org)与 [GLM-4 原机构里程碑](https://www.zhipuai.cn/en/about) 定点核 GLM3/4 公开日期近邻，未发现本日具名事件。 |
| 百度 ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)、[2023-10-17 的 ERNIE 4.0 历史](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)及 [千帆模型旧记录](https://qianfan.cloud.baidu.com/qianfandev/model/77)；均只证已知范围。 |
| 小米 MiMo | [MiMo](https://mimo.xiaomi.com/) 与 [首代官方模型项目](https://github.com/XiaomiMiMo/MiMo)报告/日志指向 2025，因此来源期内不适用。 |
| MiniMax | [英文技术入口](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)、[GitHub 组织](https://github.com/MiniMax-AI) 已限历史日期和 abab/长上下文/多模态主题；目录主要为后续发布，此日没有可归属的具名技术条目。 |
| Seed | [英文 Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 和 [GitHub](https://github.com/ByteDance-Seed)，另核实际 API 返回到末页，见下。 |

### Seed 历史目录

[论文年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)及[文章年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)，请求 `publish_year=2024&count=20&order_desc=true`，读 `sub_article_list[].ArticleMeta.PublishDate` 和内容标题、原作者链接。默认空响应不是零命中；按站点 locale 请求 `x-tt-locale: US` 后成功读到：

| 类型 | 实际页 token 与有效行 | 日期停止位置（北京时间） |
| --- | --- | --- |
| 英文论文 | 0/20/40 各 19/18/10；总量字段 52、共返回 47；token 40 无后页 | 页 40 的 05-01→01-19 已越过本窗。近邻目录标 SDXL-Lightning 03-02 与 Painting with Words 03-10；[03-02 条目原论文](https://arxiv.org/abs/2402.13929)及 [03-10 条目原论文](https://arxiv.org/abs/2503.07906) 提交记录可见，不以目录日替原事件。 |
| 英文文章 | 0/20 各 2/0；总量字段 31、token 20 无后页 | 实有行只见 12-12、10-11，不能判定其余文章日期。 |
| 中文方向复核 | `x-tt-locale: CN` 文章 token 0/20/40 为 2/0/0（总量字段 43）；论文 0/20/40 均无行（总量字段 52）；两组 token 40 均是终页 | 中文回包无可用于本日归属的具名补充，不能覆盖英语差额。取得等价日期全表或具名历史原件时只恢复该源。 |

日期判断始终分开 catalog `PublishDate` 与作者正文首公开；当前只针对 03-04 搜索、天界抽核和目录差额，不从缺失记录构造无命中或归并统计。

## llama.cpp：定点代码触发

[主干 HTML 查询](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-03T16%3A00%3A00Z&until=2024-03-04T15%3A59%3A59Z) 返回 20 条，首尾均越过目标日，GitHub 日期筛不能代替核 `committedDate`。按回包时区转换，5 条如下（由早到晚）；`7d43c58` patch 的作者时刻不同，更不使用作者提交时刻为公开主干事件。

| 北京时间 03-04 | 主干提交 | 处置 |
| --- | --- | --- |
| 15:57:20 | [5a51cc1](https://github.com/ggml-org/llama.cpp/commit/5a51cc1bb4592f0d71f9af89cd08b11a066ba447) | 回读实际交互停止分支，只证明最后一个 special token 的新增路径。 |
| 16:08:19 | [82f3e66](https://github.com/ggml-org/llama.cpp/commit/82f3e668adafba647de703f835991e91a96b5ac4) | 初始化从字面量改符号 seed，无随机数机制变化事实。 |
| 16:39:10 | [7d43c58](https://github.com/ggml-org/llama.cpp/commit/7d43c585dc174bb586775c22c15e5db9242b5b4b) | 批维索引与算子新增，不从 patch 推构建/速度。 |
| 16:40:04 | [a0fc626](https://github.com/ggml-org/llama.cpp/commit/a0fc62661f0fd2a9edd10ae5617345bbbf972f42) | sync 脚本标记，不能重复算实现。 |
| 19:22:08 | [4ffcdce](https://github.com/ggml-org/llama.cpp/commit/4ffcdce2ff877ebb683cd217ea38faf20faa5ffe) | 显式模板 alias 与原启发式并存，报告版本事实。 |

上界外的低比特状态枚举等不是 03-04 事件。两项与本文主题近邻：[6d341ab](https://github.com/ggml-org/llama.cpp/commit/6d341ab6c53cd51f2921d986d0090cc8b049b39a) `2024-03-04T18:24:00Z` 与 [29ae62d](https://github.com/ggml-org/llama.cpp/commit/29ae62d2ae163e2b68aa0ad3bf2ab4636de0c957) `2024-03-04T20:31:20Z` 均归北京 03-05；未以主题相似向本窗移动。
