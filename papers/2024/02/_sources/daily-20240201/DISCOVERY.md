# 2024-02-01 Daily：来源与筛选

目标是报告日的前一个北京时间自然日 2024-01-31（UTC 2024-01-30 16:00 至 2024-01-31 16:00，不含右端）。2026-12-04 启动时，报告目录和同日来源目录均不存在，Git 无对应跟踪记录，无可继承的当日 §5 或候选。范围仅本日；另按主会话写前批准写入 Ch63、Ch42 各一段，未写索引或学习状态，最后一轮来源收尾不再改 Books。

## 官方原榜与实际停止点

[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240131&to=20240131&filter=statuscode%3A200&output=json) 定位 [arXiv CS 原榜回放](https://web.archive.org/web/20240131020309id_/https://arxiv.org/list/cs/new)，CDX digest `I6FNL7EMTFDZMJE6SGFIEXJH4KEFKNXA`。取回 HTTP 200、1,312,206 bytes，SHA-256 `97bc2fe0b8da6161f8b8a1b9fc064bafd6654c7ba22fcd95ffa72ac8546cca22`。原时刻 `2024-01-31T02:03:09Z` 是快照时刻而非首次公告时间；依据正文 `announced Wed, 31 Jan 24`，收件日期 Mon 29–Tue 30。首尾各有 `1-654`，结构化计数 New #1–390、Cross #391–431、Replace #432–654，唯一 ID 654。未使用 Catchup；未接触暂停来源。

初步标题查漏限 New/Cross 的语言模型/多模态/扩散、Transformer、量化/蒸馏、GPU/流水线、MoE/状态空间、Agent/RAG/记忆及同义词，结构扫描到 #431；Replace 到 #654，仅定位同主题的版本变化线索，非逐篇结案。下表已读完整原榜题摘；随后扩充不受首批校准结果影响的官方来源与其他题摘。

## 首批准入核查包

主会话（非本日报作者）从 01-31 官方原榜完整题摘独立交叉核对 #35/#156/#270/#352 与 #102/#197，确认前四项准入、后两项代表排除合理。随后回报独立核 Dally 算法 1–2/T2/T3、MT-Eval T7/论文的 180 条人工评分响应/任务覆盖、SAL-PIM 4.72×/1.83×及局部逻辑、AR2Diff T2/§4.7；该轮未扩成整日或书后验收。MT-Eval 已有覆盖、SAL-PIM 仅报告；Dally 与 Qwen 经写前批准各落一段，等待独立写后复核。

后续主会话定点核对 #109/#164/#289/#369/#384、#508/#551 原表和 Win/MWR 等数据，只认可绑定设置的对照，不等同批量复现或普遍成立。另核 #636 v1/v2，确认 v2 Table 5 是五种子条件消融、horizon 表移到 Appendix D，端点收益仍限线下疏奖励反侧；#583 v1/v2 确认 Kendall W 不是新增，Fig.5 重表达已有失败率及同人口结论，Table 4 去 Sat 列无新证据，排除。本次独立核对不替代源覆盖或 Books 的写后复核。

| 原榜编号／原始材料 | 作者初筛与下一层问题 |
| --- | --- |
| #35 [GPU Cluster Scheduling for Network-Sensitive Deep Learning v1](https://arxiv.org/abs/2401.16492v1) | 拟入：快速填碎片与把高通信作业等到近邻资源之间存在取舍；网络敏感度参与 delay/preemption 和计时器选择。审阅要分清合成仿真网络与真实 trace，比较作业分布、抢占代价与拥塞假设。唯一可能 owner `PLATFORM-GPU-SCHEDULER`。 |
| #156 [MT-Eval v1](https://arxiv.org/abs/2401.16745v1) | 拟入：同一交互问题构造成单轮参照和多轮版本，区分知识/基础能力与距离、历史错误传播。须核对历史是否模型生成、交互任务如何评分及配对如何控制难度。Owner `PLATFORM-EVALUATION-SYSTEM`。 |
| #270 [SAL-PIM v1](https://arxiv.org/abs/2401.17005v1) | 拟入：把受 HBM 外部带宽限制的 decode 运算移到子阵列，用近似查表覆盖非线性；须区分周期模拟、局部 CMOS 实现和全系统测量，并关注 prefill/输出长度与数值边界。Owner `INFER-GPU-MEMORY`。 |
| #352 [Transfer Learning for Text Diffusion Models v1](https://arxiv.org/abs/2401.17181v1) | 拟入：AR checkpoint 经继续训练改为扩散解码，改变分解方式与并行/质量折中；作者已有翻译反侧，须核 prefix 与双向目标、训练预算及未实测的成本主张。Owner `MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| #102 [TeenyTinyLlama v1](https://arxiv.org/abs/2401.16640v1) | 摘要初判不入：巴西葡语开放小模型有实用价值，摘要主张未显示超出特定语种、许可与部署档次的机制差别；如方法显示新的 tokenizer/data-mix 因果控制，再局部重开，而不是用语言新颖性准入。 |
| #197 [EarthGPT v1](https://arxiv.org/abs/2401.16822v1) | 摘要初判不入：复用多模态指令学习整合遥感传感器/领域任务；当前主张围绕遥感数据与特定任务分数，不显示可迁移的融合或运行机制证据。 |

## 同期机构入口与实际停止点

| 入口 | 实际看到的边界和发现 | 作者处置 |
| --- | --- | --- |
| OpenAI [原始研究文章](https://openai.com/index/building-an-early-warning-system-for-llm-aided-biological-threat-creation/) / [API 变更](https://developers.openai.com/api/docs/changelog) | 研究页署 01-31，原始页面当前嵌入的 `publicationDateText` 同为日期文本，未见可用的该篇发布时刻；API 条目跨 01-25/02-01。两条是不同发布面。 | 经主会话确认仅收随机条件分配、经验分层、书面代理与非显著性解释。无操作材料，不写 Books。按官方 date-only，不把抓取时刻或其他卡片的 `time` 代入。 |
| Anthropic [同期 Research 快照](https://web.archive.org/web/20240131175852id_/https://www.anthropic.com/research) / [Sleeper Agents 原文](https://www.anthropic.com/research/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training) | 回放 01-31 17:58:52 UTC，落在窗口右端之后约两小时；当页一月显示 01-14，原文同样标 01-14。 | 排除该篇，不把抓取时间算原文发布。另已补查 News 两侧回放（见下文），均不推断全站零。 |
| Google [Research Blog 一月归档](https://research.google/blog/2024/01/) / [DeepMind Publications 第 6 页](https://deepmind.google/research/publications/page/6/) | 归档 01-31 MobileDiffusion，下到 01-26 mixed-input matmul、01-23 Exphormer；DeepMind 列表跨界为 02-01 两项至 01-26 Learning Universal Predictors。 | 主会话核 [01-31 博客 Results](https://research.google/blog/mobilediffusion-rapid-text-to-image-generation-on-device/) 原图与[旧 v1 Table 5](https://arxiv.org/html/2311.16567v1)，仅收新增厂商本机计时；OS、优化器和同质量未配平，不重收架构和一步机制。文章日期正文为 date-only，未找到可转换为北京时间的文章发布时间。 |
| Meta [CodeLlama 官方模型 history](https://huggingface.co/api/models/codellama/CodeLlama-70b-Instruct-hf/commits/main) | 官方模型工件的 1 月发布/模板落在 01-29 17:34:45Z 至 01-30 09:07:17Z；最新所见一月条目 `5f7c1169`（聊天提示说明），均早于窗口左端。 | 该线排除；需 Research/Engineering 的同窗来源，不能以一个仓库代目录。 |
| Qwen [Qwen1.5 官方发布](https://qwenlm.github.io/blog/qwen1.5/) / DeepSeek [DeepSeekMoE 官方仓库](https://github.com/deepseek-ai/DeepSeek-MoE)及[原论文](https://arxiv.org/abs/2401.06066) | Qwen1.5 官方日期 02-04；DeepSeekMoE arXiv 01-11、仅 v1，[16B base 官方模型历史](https://huggingface.co/api/models/deepseek-ai/deepseek-moe-16b-base/commits/main)止于 01-12 03:12:15Z 的 README 更新 `521d2bc4`。 | 这些事件不在本窗；对应模型原件已锁，不能推整个官网零。 |
| Moonshot [官方产品回顾](https://platform.kimi.com/blog/posts/kimi-latest) / [开放平台变更](https://platform.kimi.com/blog/posts/changelog) | 官方回顾确认 01-31 开放平台公测、`moonshot-v1` 最高 128k；当前变更页往前只到 2024-04-30，不覆盖本窗。 | 公测是同窗产品史，不是检索保持、上下文数值、算子或部署性能证据；暂不作技术候选。若找到当时有技术差额的官方稿可局部重开，不用后来的缓存或多模态能力回填。 |
| Z.ai [Research](https://www.zhipuai.cn/zh/research) / [历史 ChatGLM3 仓库](https://github.com/zai-org/ChatGLM3) | 现 Research 入口未到 2024-01；[官方回顾](https://www.zhipuai.cn/zh/news/8)的 04-21 页面明确首代 GLM-4 在 01-16 DevDay 发布。[ChatGLM3 当窗 commit](https://github.com/zai-org/ChatGLM3/commit/cb306a79)（05:41:41Z）及随后合并 `5293ef2e` 邻近历史可复核。 | 当窗实变更为 notebook 说明和 demo 文件的 `peft>=0.7.1 → >=0.8.1`，不作新微调机制；首代 GLM-4 不移窗。Research 入口与仓库是不同范围。 |
| Seed [Publications](https://seed.bytedance.com/en/public_papers) | 默认首屏仅至 2026-09；进一步使用官网筛选器同一[公开 JSON 数据入口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&page_token=0&count=20&order_desc=false&publish_year=2024)，`x-tt-locale: US`，业务状态 0、年度 total 52。升序首两条是 [Depth Anything](https://arxiv.org/abs/2401.10891)（目录 01-19）与 [MegaScale](https://arxiv.org/abs/2402.15627)（02-23），第三条已到 03-02。两篇均未出现在目标 CS 原榜；提交史也在不同日期。 | 2024 Publications 的日期夹点已通过，不是现站空推零；不把目录日期当 arXiv 公告日，不延伸到未覆盖的其他字节渠道。 |
| 文心 [研究入口](https://ernie.baidu.com/zh/research/) / [千帆模型动态](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) / [私有资源池版本](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/2lktec9ey) | 研究首屏到 2025-06-30 并有“查看更多”；千帆模型动态正文越过 02-01（Qianfan-Chinese-Llama-2-7B-32K、ERNIE-Speed-8K、4.0 functions），下一行 01-25（4.0 新增 max_output_tokens），并读到一月最后 01-04 后进入 2023 及以前。 | 模型动态表无 01-31；私有资源池清单又记 ERNIE-Speed-8K 初始版本为 02-05，两日期均在窗外，不裁定哪条是全局首发。已追到“查看更多”的实现没有历史分页，见下文；不能由模型动态推出研究全覆盖。 |
| MiniMax [官方中文技术博客](https://www.minimax.cn/blog) / [abab 6.5 作者公告](https://www.minimax.io/news/abab65-series) | 技术博客目前所见到 2025-01-15；作者 abab 6.5 文章署 2024-04-17。 | 已补早期开放平台回放，实际只读到应用壳（见下文）；不能以 6.5 日期代替整条线。 |

同窗补查：

- OpenAI [Research 01-31 19:40Z 回放](https://web.archive.org/web/20240131194027id_/https://openai.com/research)首条为 Preparedness，当页下项是旧 Weak-to-Strong Generalization 与 agentic governance；[Blog 01-29](https://web.archive.org/web/20240129211701id_/https://openai.com/blog)和[02-01](https://web.archive.org/web/20240201211653id_/https://openai.com/blog)的可读 HTML 同长 163,992 字节、首条均为旧 embeddings/API。文章旧路径 CDX 本次可见首个捕获为 01-31 18:24Z，晚于目标 BJT 窗的 UTC 右端；只是“至迟抓取时已公开”，不能当发布时间，也不能据它把官方 date-only 的候选移日。
- Google Research Publications [01-24 回放](https://web.archive.org/web/20240124020413id_/https://research.google/pubs/)和[02-02 回放](https://web.archive.org/web/20240202191750id_/https://research.google/pubs/)均读到首屏 15 个 publication 链接。后页换入可迁移主题的 StreamVC、Chain-of-Table、Learning model uncertainty 和 ShapeIt：前两项分别已有 [arXiv 2401.03078](https://arxiv.org/abs/2401.03078)（01-05 v1）和 [2401.04398](https://arxiv.org/abs/2401.04398)（01-09 v1、01-19 v2）的收件记录，目标原榜未见这些修订；不把重收录算首发。后两项按日报 §5 留精确恢复条件，不由晚回放约束出唯一日。
- Meta [01-29](https://web.archive.org/web/20240129125156id_/https://ai.meta.com/research/)和[02-05](https://web.archive.org/web/20240205052550id_/https://ai.meta.com/research/) Research 的 HTML 各见相同 6 条精选（2022–2023；NLLB、LLaMA 等）；原 `See all publications` 和 research.facebook.com 出版目录本次均跳到登录/临时限制，没有绕过。[Engineering 一月](https://engineering.fb.com/2024/01/)见 Cinder 01-18、GenAI 01-11，结果不替代 FAIR 论文。
- DeepSeek [研究与动态](https://www.deepseek.com/news/)正文“查看全部”的 [发布页面数据](https://www.deepseek.com/_next/static/chunks/app/%5Blocale%5D/news/page-e556bbdd0f87cbcc.js) 中，早端连续条目为 DeepSeek-VL 03-11、DeepSeekMath 02-05、DeepSeekMoE 01-11、DeepSeek LLM 2023-11-29。日期是厂商目录字段；与三个官方仓库的当窗 fence 共同核覆盖，不重定这些作品的日期。
- Seed 补 [公开英文 Blog 的 2024 年筛选](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&page_token=0&count=20&order_desc=false&publish_year=2024)，以此前同域官网数据接口（`article_type=2`，`x-tt-locale: US`）实际从 token 0 到 20，业务状态 0，末页 `has_more=false`。两页各只返回一条英文卡片，日期 10-11、12-12；接口 total 31 不等该语种实际显示 2 条，不能据此证全站 31 条都无命中。
- 百度 [研究目录](https://ernie.baidu.com/zh/research/)页面正文已有 17 条带日期的文章卡，最早 2025-06-30；[页面公开脚本](https://ernie.baidu.com/_astro/home.6StgHxRL.js)的“查看更多”只在已有卡片数组切换前六条/全显示，不请求旧分页。官方 PaddlePaddle/ERNIE 主分支同 01-28 16:00Z 至 02-04 16:00Z 查询成功但无提交。加上已核的千帆历史表，限定三个实际入口，不把重建后的博客缺少 2024 当同期零。
- 智谱 [官方发布说明](https://docs.z.ai/release-notes/new-released)正文止于 2025-09-30 GLM-4.6，旧根路径在 01-22 至 02-08 的 exact CDX 无状态 200 快照。MiniMax [Agent Tech Blog](https://agent.minimax.io/docs/techblog)跳到 Code Research，归档最早 2026-09-19；旧 `www.minimaxi.com/` 同 CDX 条件无快照。不是两家 2024 年没有发布；如有同期官方技术公告/原始 dated artifact，可仅重开相关项。
- Anthropic [News 01-23](https://web.archive.org/web/20240123004341id_/https://www.anthropic.com/news) 与 [News 02-02](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news) 的官方 HTML 正文分别提取 63 个唯一的 `/news/` 链接，集合无新删，两端最新都为 01-14 的 Sleeper Agents，下一条 2023-12-19。由此关闭实际查看的 News/Research 目录范围，不证明未列/下架文章为零。
- Qwen [旧仓 commit window](https://api.github.com/repos/QwenLM/Qwen/commits?since=2024-01-28T16%3A00%3A00Z&until=2024-02-04T16%3A00%3A00Z&per_page=50) 共 8 条，01-30 到 02-01。两条技术变更独立处理：[流式 stop](https://github.com/QwenLM/Qwen/commit/a7be70ab412e8141fc60a35213423483130eb54e) 主线合入 `b7929179`，入候选，精确证据与写前见日报；[构建配方与 Ascend README](https://github.com/QwenLM/Qwen/commit/99b13b4fd234ee52c197ce00db705b39a7242ce7) 固定 CUDA 12.1、`tensorrt_llm==0.8.0.dev2024011601` 和上游 revision，只加独立 Dockerfile、说明支持范围/词表入参；不作新编译机制或支持范围实测候选。Qwen2 同 Git API 日期 fence（01-28 16:00Z 至 02-04 16:00Z）无主线提交；[旧 Publication](https://qwenlm.github.io/publication/) 只列选文，不能代完整论文目录。
- Meta [精确源仓 70B 发布提交](https://api.github.com/repos/meta-llama/codellama/commits/1af62e1f) 为 01-29 16:04:42Z；前述模型工件与仓库相互支持窗前处置。DeepSeekMoE 官方 Git 主线同 Qwen 日期 fence 无提交；仅覆盖该仓库，不覆盖其他公开渠道。
- DeepSeek-Coder 同 fence 的五条夹界是 01-29 02:55Z（`9d2c23c9`）和 02-02 02:42Z（`5ca49c93`）；DeepSeek-LLM 同 fence 的两条在 02-02/04。Moonshot 早期的 `MoonshotAI-Cookbook` 与 `moonshotai.github.io` 同 fence 各无主线提交，组织公开仓按创建时间排，下一邻界是 02-06 的 `awesome-moonshot-api`；有作者公测记录但不能从 repo 找到机制发布。MiniMax-AI 公开仓同向最早为 2025-01-14 的 MiniMax-01；技术邻界 [Lightning Attention-2](https://arxiv.org/abs/2401.04658) v1/v2 分别在 01-09/15 提交，非 01-31 CS 原榜条目。均不当全组织/产品史覆盖。
- 智谱收尾：官方 [Python v4 SDK 主线同 fence](https://api.github.com/repos/MetaGLM/zhipuai-sdk-python-v4/commits?since=2024-01-28T16%3A00%3A00Z&until=2024-02-04T16%3A00%3A00Z&per_page=50) HTTP 200 仅一条 [`afc42d4d62`](https://api.github.com/repos/MetaGLM/zhipuai-sdk-python-v4/commits/afc42d4d62)，01-31 06:28:51Z，唯一文件 `zhipuai/_client.py` 的 `chat` 类型由模块改成 `Chat` 类，不是服务端功能新发布。[旧 SDK](https://api.github.com/repos/zhipuai/zhipuai-sdk-python/commits?since=2024-01-28T16%3A00%3A00Z&until=2024-02-04T16%3A00%3A00Z&per_page=50)同 fence 返回空数组；[作者包发布元数据](https://pypi.org/pypi/zhipuai/json)在 01-22 至 02-08 无版本工件，往前可见 2.0.1 的 01-16 上传。01-22 至 02-08 的旧平台根路径与 `/dev/api` exact CDX 各一条，均为 02-03；两份回放 [根页面](https://web.archive.org/web/20240203082941id_/https://open.bigmodel.cn/)／[API 页](https://web.archive.org/web/20240203073853id_/https://open.bigmodel.cn/dev/api) 均 HTTP 200，正文只到加载占位。只在可读的同期官方发布正文或带日期工件出现时重开，不能由包与仓库覆盖推断平台覆盖。
- MiniMax 收尾：旧 `api.minimax.chat/` 的 [01-22 至 02-08 prefix CDX](https://web.archive.org/cdx/search/cdx?url=api.minimax.chat%2F&matchType=prefix&from=20240122&to=20240208&filter=statuscode%3A200&output=json&limit=100) 返回唯一 200 HTML 记录，时间 01-29 14:37:42Z；[源站回放](https://web.archive.org/web/20240129143742id_/https://api.minimax.chat/) HTTP 200，但去脚本后正文仅 `<div id="__next"></div>`，无发布史，旧 `/document` 和 `platform.minimax.chat/` 同期 exact CDX 无 200 条目。现站历史边界、旧域索引和早期仓库均不足以证明 01-31 无发布；须有可读的同期官方 abab / 开放平台技术公告或带日期版本工件才重开，不以转载采为原件。

## 原榜后续具名定位

版本号取当日原榜和 arXiv history 交集；从精确 HTML 对照章节、段落和表，不以当代 latest 或收件日代公告日。以下是准入筛选，不是独立语义复核。

| 原榜 | 差额与处置 |
| --- | --- |
| #541 [2310.09499v1](https://arxiv.org/html/2310.09499v1) → [v2](https://arxiv.org/html/2310.09499v2) | 正文结构及表、段落文字对照的增加是致谢；未见技术主张差额，不按新版本准入。未验站外代码。 |
| #551 FreeNoise [2310.15169v2](https://arxiv.org/html/2310.15169v2) → [v3](https://arxiv.org/html/2310.15169v3) | §4、Table 1、Appendix A：50 步 DDIM 两版都有；v2 是 100 个挑选 prompts、每法 2400 长视频，v3 为 512 个 EvalCrafter prompts × 4 个噪声种子、每法 2048，64 帧切成四段对照 8192 个直接生成的 16 帧参考。FreeNoise 行 FVD/KVD 166.17/8.12 → 85.83/7.06、CLIP-SIM 0.2312 → 0.9732，推理时长同为 25.75s。是新评价证据而非同口径纵向质量提升，不由分段指标推出整个视频的长期一致性；拟入重要修订，需独立校准。 |
| #636 DiffuserLite [2401.15443v1](https://arxiv.org/html/2401.15443v1) → [v2](https://arxiv.org/html/2401.15443v2) | v2 新增带/不带 value condition 的消融（例：Hopper 103.6/103.1，Kitchen 74.0/54.1），正文旧 horizon 表后移到附录 Table 6。#636 用 v2，而非在 01-31 02:50:41Z 提交的 v3；五种子归一回报不授通用实时控制结论。 |
| #508 Efficient Benchmarking [2308.11696v3](https://arxiv.org/html/2308.11696v3) → [v4](https://arxiv.org/html/2308.11696v4) | DIoR 和 Flash-HELM 在 v3 已有；v4 Appendix A 单列 MWR 定义，§5.4 Fig.4 的比较明确为 MWR difference 的 95% CI，新增 Appendix F Fig.13/14 在同类重采样下对照 scenario/subscenario 两种 MWR 随示例数的名次互换概率。拟按新增评价反侧校准，不能把旧 Flash-HELM 报成新算法。 |
| #583 Multi-Prompt [2401.00595v1](https://arxiv.org/html/2401.00595v1) → [v2](https://arxiv.org/html/2401.00595v2) | 核心规模仍是 6.5M/20 LLMs/39 tasks。主会话确认 Kendall W 已在旧版，v2 §5.3 保留 Saturation 为 CPS 因子；Table 4 去掉 Sat，MaxP/AvgP/CPS 数值相同。Fig.5 改画同一人口上的通过比例，旧版已有相应失败率对照，图法变化不是新实验。无净新证据，不入当窗，只留排除理由。 |

### New/Cross 补充初筛

| 原榜 | 作者初判与恢复点 |
| --- | --- |
| #289 [CRUD-RAG v1 §4、Table 5](https://arxiv.org/html/2401.17043v1) | 拟入校准：基于固定 GPT-3.5、chunk/embedding/top-k 起点，每次换一个 RAG 部件；BM25/Dense/Hybrid 的排序随续写、摘要、跨多文档 QA、纠正而变。重点是按任务分切比较与代理分账，不是新检索算法，也不能由一次只换一项泛化交互效应。先核 §4.1/4.4 是否足以归到 `PLATFORM-EVALUATION-SYSTEM`。 |
| #369 [MouSi v1 §2.4、§3.2.3](https://arxiv.org/html/2401.17221v1) | 拟入校准：位置分配 share-all／share-by-row 和视觉 token merge 是不同旋钮，较少位置编号不自动少 token、KV 或 attention FLOPs。复核位置消融与专门形状任务反侧；多 encoder 融合本身不作为准入理由。 |
| #162 [SwapNet v1](https://arxiv.org/abs/2401.16757v1) / [IEEE DOI 记录](https://api.crossref.org/works/10.1109/TMC.2024.3355764) | 具名时间缺口：期刊 DOI 元数据 01-18 创建、只列 09 月出版，无 online date；创建时间不证明已公开。[IEEE 页面](https://ieeexplore.ieee.org/document/10403957)本次止于人机检查提示，未绕过。须原出版方在线日或同期公开作者版才能判断 01-31 是否首次公开；作者摘要的 11 个端侧 DNN 任务不是 LLM 实测。 |
| #23 [KAUCUS v1](https://arxiv.org/html/2401.16454v1) | 主会话复核 §4 Figs.3–8，两个 SteamSHP 口径共享模型底座，FastChat/SteamSHP 均为模型代理，不能按多套独立真人验证计。无受控真人泛化证据，本次不另立机制候选。 |
| #178 [ScaleEval v1](https://arxiv.org/html/2401.16788v1) | 主会话独立核 §6/§7、Tables 3–4；仅收独立专家对照和单评委胜出的反侧，不用 ScaleEval 自参照外推，不授多评委多样或能替人审。见日报 §4。 |
| #109 [WMAR v1](https://arxiv.org/html/2401.16650v1) | 作者入选：Procgen/Atari 给出共享结构与异构任务反侧，不是仅在游戏上堆分；Ch25 已有两人口重放和可塑性约束，完整证据见日报；未把后续 ARROW 证据归给早版。 |
| #106 [概率一致性 v1](https://arxiv.org/html/2401.16646v1) | 读原榜及 Discussion，主会话确认频率 calibration 是研究假说。观察到的公理偏差并不验证改进方案，不作为新的校准设计准入。 |
| #336 [矩阵熵代理 v1](https://arxiv.org/pdf/2401.17139v1) | 精确 PDF 可读，主会话核 Def.4.1、§5.2–5.3 Tables 1–2、Figs.2–3；仅入选换模型/输入时内部谱代理与实际评价目标分离的反例。HTML 失败不构成外缺；见日报 §4。 |
| #164 [BLAQ](https://arxiv.org/html/2401.16760v1) / #384 [YONOS-SR](https://arxiv.org/html/2401.17258v1) | 作者新增准入：前者公开可重验的试探梯度稳定性取舍、AAAI DOI 出版在 03-24；后者 Fig.3 与 Table 4 有固定原 decoder 和一步 decoder 交叉消融，区分输入退化难度与去噪步数。两个限定证据均在日报 §4，需独立核，不写 Books。 |

### 原榜具名安全与验证条目

| 原榜 | 定点证据与处置 |
| --- | --- |
| #385 [精确 v1 §4、Table 1](https://arxiv.org/html/2401.17263v1#S4) | 主会话已独立读该段与表；作者仅采受限 Starling-7B、同 50 道评估题的条件对照、基础拒答与不安全响应发生率分账，并保留非零残余。仅报告独立防护验收反例，不外推到外部适应、普通任务性能或权限。 |
| #87 [精确 v1 §1 的披露状态](https://arxiv.org/html/2401.16603v1#S1) | 作者说明论文主要保留 01-16 披露；[公开披露记录](https://nvd.nist.gov/vuln/detail/cve-2023-4969)日期 01-16，[AMD 公告的修订表](https://www.amd.com/en/resources/product-security/bulletin/amd-sb-6010.html)列 01-16 初发、01-26 更新、其后下一条 05-07。作者的状态说明分别是 Apple 部分系列确认修复、Qualcomm 仅部分设备有更新、AMD 仍在评估；论文状态段本身标作 02-01，不当作本窗新修复日期。未见当窗新增且可采用的厂商防护或独立验证，排除，不从现行公告倒推旧设备状态。 |
| #112 | 读原榜完整摘要，未提供可单列的防护对照；不采其余主张。 |
| #168 | v1 §6.2–6.3、Table 7：防护前后仅在一个微调模型及该研究基准上比较，训练资料衍生自研究基准；普通问答只作定性观测，缺独立外部验收与受控的普通任务性能对照。不采泛化声称，不另作机制候选。 |
| #383 | v1 §6、Fig.4：只取防护结果范围；受限模型和两套内部题组，不同条件改善幅度不一，未提供外部或普通任务配平验证。不收局部防护数字为独立新增贡献。 |
| #184 [精确 v1 §§V-A、VI](https://arxiv.org/html/2401.16797v1#S5.SS1) | 仅核编译语义验证：单加速器设计及其改版，形式工具未解的部分由预测和见证辅助；无反例不等于证明有效，案例不证明外部验证覆盖或一般部署可靠性。不另收为防护或通用验证候选。 |

不记录安全条目的利用机制、输入、步骤或复现。#162 仍是上述精确外部日期缺口，不是具名初筛待办。

## Books 写前定位（只读）

| 脚注原件 | 已实际对照的 owner 章节 | 提交给主会话的比较问题 |
| --- | --- | --- |
| #35 | [Ch63 Fragmentation 为什么会发生／Gang、Queue 与 Fairness](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生)已讲 topology segment、通信组 placement、profile 成本、checkpoint-aware preemption。 | 仅若精确证据支持同一工作负载以网络敏感度决定“现在放/等近邻”，并且相对固定等待的差异可归因，可在 topology constraints 之后提窄补充；不复制 topology 概述，也不由模拟推生产。 |
| #156 | [Ch66 多轮评估要区分 Context Length 与 Intent Supersession](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多轮评估要区分-context-length-与-intent-supersession)已有 turn-matched controls、历史身份、轨迹评分与分母。 | 检查单轮将全部必要上下文重述是否真正配平、历史正确性如何控制；若只佐证已有同难度参照，则仅报告；只有不同的 history/error 分解才需提议。 |
| #270 | [Ch54 从单设备 HBM 到异构近数据与池化状态](../../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态)已讲外部搬运与阵列/系统分账、异构侧下推和数值边界。 | 真正的新分支才是单一 HBM 子阵列的查表覆盖、数据映射与回退形成独立推理链；不能把既有近数据结论换一个数字；区分内部数据通道与真实外部链路。 |
| #352 | [Ch24 AR 权重可以成为 Masked Diffusion 的兼容起点](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ar-权重可以成为-masked-diffusion-的兼容起点)已有冻结 prompt／双向 target、继续训练预算、负对照。 | v1 §4.1 定位到 SUNDAE 在表面 token 空间做离散随机替换，不是连续潜空间，也不等同 [MASK] 吸收态。核复用接口和翻译反侧是否真的改变兼容边界；若仅提供历史局部例子则仅报告。 |

上述是写前对照坐标。实际批准和写入仅限 Ch63 L116、Ch42 L155；其余章节、其他日报、共享状态和索引未改。独立写后复核未记录，作者冻结后由主会话从这两处正文接续。

精确证据路径：[Dally v1 §4.3、§5.1–5.2](https://arxiv.org/html/2401.16492v1#S4.SS3)、[MT-Eval v1 §3.1、§4.3–4.6](https://arxiv.org/html/2401.16745v1#S4.SS6)、[SAL-PIM v1 §IV–VI](https://arxiv.org/html/2401.17005v1#S5)、[AR2Diff v1 §4.1–4.7](https://arxiv.org/html/2401.17181v1#S4)。定点审阅见[日报 §4](../../01/README.md#4-证据与知识整合)。
