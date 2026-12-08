# 2024 Weekly：周频机构来源索引

检查起点 `2026-12-08T13:11:09+08:00`。仅 `RESEARCH_SOURCES.md` 周频 `SRC-MISTRAL` 至 `SRC-METR` 的 16 家官方公开入口。W01～W52 的北京时间来源范围为 2023-12-31～2024-12-28；12-29～31 归 2025-W01，不重跑。首尾夹界仅作检查边界。

此页是来源记录，不是周报候选表或完成证明。日期默认是官页日签（原件未给时区时不将其改称北京时间，也不补造时间）；以明确的原件发布时刻/公告确定具体周窗。博客、论文、权重、代码、API 分别去重；周作者仅对确属该窗、Daily 未处理且有差额的内容继续。目录覆盖只限列出的公开切片；不重扫每日源，不用 Catchup，不恢复暂停源，不打开风险材料正文。

## 1～3 月：先交付的具名入口

| 官签 | 机构／原件 | 可能的技术差额及停止点 |
| --- | --- | --- |
| 01-16 | Mistral [流式响应 token usage](https://docs.mistral.ai/resources/release-notes/2024-01-16-token-usage-in-streaming-requests) | 仅把 usage 的流式返回当可计费/可观测接口线索；不推采样、计费实现或已验证 SDK 行为。 |
| 01-16 官博；v1 提交 01-12 | Ai2 [The unreasonable effectiveness of easy training data](https://allenai.org/blog/the-unreasonable-effectiveness-of-easy-training-data-0a66e2ea6fa7)、[v1](https://arxiv.org/abs/2401.06751v1) | 可筛 easy-to-hard 监督难度、标注噪声和成本的条件；ICL、线性读出、QLoRA 不算同一个训练结果。官签不创造新论文日；不展开领域应用。 |
| 02-01 | Ai2 [OLMo 初发](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580)、[伴随公告](https://allenai.org/blog/hello-olmo-a-truly-open-llm-43f7e7359222) | 同族两卡；开训练数据、配方、模型、沿训练足迹的可复查性。分别核论文、实传 checkpoint 与数据先前版本；不能把 Dolma 首发挪到本日。 |
| 02-26 | Mistral [Au Large](https://mistral.ai/news/mistral-large/)、[端点契约](https://docs.mistral.ai/resources/release-note/2024-02-26-mistral-large-and-mistral-small-api-endpoints)、[工具调用与 JSON](https://docs.mistral.ai/resources/release-note/2024-02-26-function-calling-and-json-mode) | 版本端点与滚动 alias 分开；Small/Large 的 JSON output 与工具参数生成不同于 JSON Schema、执行授权或新模型机制。当前页面的停用提示不是 2024 发布事实。 |
| 02-29 | METR [Portable Evaluation Tasks](https://metr.org/blog/2024-02-29-metr-task-standard/) | 仅消费任务定义/评分与 runner 的可移植接口，非任务内容、攻防或自主操作流程；先核 2024 快照，不用现行规范反推。 |
| 03-20 | Ai2 [RewardBench](https://allenai.org/blog/rewardbench-the-first-benchmark-leaderboard-for-reward-models-used-in-rlhf-1d4d7d04a90b) | 只取良性偏好对的 reward 判别、显式分类器与 DPO 隐式评分的接口区别；相对偏好率非下游 policy 成功。官方链接 `2403.13787`，分开核论文和数据事件。 |
| 03-21 | Sakana [Evolutionary Model Merge](https://sakana.ai/evolutionary-model-merge/) | 参数合并与推理层路由/重排的搜索空间分开。官页顶端 2025-01-28 更新含新增实验，2024 只用当期段、确版旧稿与当期资料。 |
| 03-28 | Mistral [JSON mode 扩到所有当时模型](https://docs.mistral.ai/resources/release-note/2024-03-28-json-mode-available-for-all-models) | 对照 02-26 只 Small/Large，是 API 可用范围增量；不证明按 schema 约束、工具调用同步扩展或解码机制新发。 |

- **日期去重提醒：** Mistral 的 [Mixtral 8x7B 发布](https://mistral.ai/news/mixtral-of-experts/)在 2023 年 12 月；[技术报告 v1](https://arxiv.org/abs/2401.04088v1) 明列 2024-01-08 提交，单独核首次公开与有没有路由或部署证据差额，不重列权重。Ai2 的 [Dolma v1](https://arxiv.org/abs/2402.00159v1) 和 [OLMo v1](https://arxiv.org/abs/2402.00838v1) 是各自论文原件；与 2023 数据及 2024-02-01 官发分开。Sakana 合并读 [2403.13187v1](https://arxiv.org/abs/2403.13187v1)（03-19T22:56:53Z 提交），不用 2025 终稿的新增实验。

## 4～8 月：具名入口

| 官签／原始时钟 | 机构／原件 | 可能的技术差额及停止点 |
| --- | --- | --- |
| v1 提交 04-12 | Ai2 [The Illusion of State in State-Space Models v1](https://arxiv.org/abs/2404.08819v1) | 来自 Papers 具名命中。核理论模型/精度假设及任务反例，区别状态存在与可实现状态追踪；按首公开归档，不用 Papers 出版年份代日。 |
| 04-15、04-17 | Ai2 [Research 第 100–108 项](https://allenai.org/research?o=99)、[OLMo 1.7–7B](https://allenai.org/blog/olmo-1-7-7b-a-24-point-improvement-on-mmlu-92b43f7d269d) | Dolma ODC-BY 为许可/资产事件，不是新训练法；1.7 核数据混合、50B-token anneal 与同族比较，不把联合变更归给单项。 |
| 04-17 | Mistral [Mixtral 8x22B](https://mistral.ai/news/mixtral-8x22b/)；[发布档](https://docs.mistral.ai/resources/release-notes)；[HF Release 240417](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/tree/76fa59362cd95eb633a4e419c24364c90674966c) | 核稀疏激活与驻留的不同成本，以及 `mistral-common` 开源 tokenizer 的接口。HF 可见 release commit `04-17T13:45:38Z`，官发/API 不证明无更早权重。 |
| 04-22 | Sakana [EvoSDXL-JP](https://sakana.ai/evosdxl-jp/) | 固定早期制品检查是否真的改变合并对象或步数/质量对照；若只是三月方法应用及日本语 checkpoint 则不再准入。 |
| 04-23 | Prime Intellect [分布式训练路线](https://www.primeintellect.ai/blog/our-approach-to-distributed-training) | 全球低带宽环境下通信与计算分层；路线公开不等于生产发布。与 07-11 可运行训练实验区分。 |
| 05-22T10:16:08Z（BJT 同日） | Mistral [7B Instruct v0.3 首个上传树](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/tree/062d6296eacfb6b23f603635cbb5cfb0b05e85fb)、[官卡](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) | [提交历史](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/commits/main)初始空壳与上传提交分开。确版树有权重、`params.json`、`tokenizer.model.v3`，官卡列 32768 词表与工具调用；查 tokenizer 与模型资产是否必须同版，不能从官卡推任意服务端点支持。 |
| 05-23、05-29 | Mistral [发布档](https://docs.mistral.ai/resources/release-notes)、[Codestral](https://mistral.ai/news/codestral/) | tool 消息必须携 `tool_call_id` 是可验接口变化；Codestral 的 FIM 是可单独检查的任务/接口，不把普通代码榜单当架构新意；保非生产许可与公开 API 区别。 |
| 06-05、08-07 | Mistral [Fine-tuning](https://mistral.ai/news/customization/)、[后续开放范围](https://mistral.ai/news/build-tweak-repeat/) | 托管和开源 fine-tuning 入口/资产交付分开；08-07 只有确有不同模型或可用接口增量才进一步读，不重报 06-05。 |
| v1 提交 06-12 | Ai2 [OLMES v1](https://arxiv.org/abs/2406.08446v1) | Papers `language model evaluation` 命中；评估协议中的提示、任务和答案计分口径变化须分别读，日期不是提交日。 |
| 06-13 | Sakana [LLM² / DiscoPOP](https://sakana.ai/llm-squared/) | 只筛偏好损失的可比较目标、搜索/留出集的预算与独立泛化；不读风险流程。 |
| 07-03T22:14:56Z（BJT 07-04）；08-21T08:40:25Z | Mistral 8x22B [对齐 mistral-common](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/56c5f47124733df7d4a5e2fc083c8ce9a950ab99)、[改用 V1 tokenizer](https://huggingface.co/mistralai/Mixtral-8x22B-v0.1/commit/988690dfcb44977ec67e8b7f7fb663087b4808c5) | 两次确版都触及 `tokenizer.model`、`tokenizer.json`、`tokenizer_config.json`；只在能核到真实 token/chat 接口差时处理重要修订，否则为同族制品边界。不要跨两次修订泛称兼容或重列权重。 |
| 07-11 | Prime Intellect [OpenDiLoCo](https://www.primeintellect.ai/blog/opendiloco) | 区分节点内更新、跨节点伪梯度同步和等待成本；以官页的实验拓扑与同步实耗为限，不从减少通信跳到同幅墙钟收益。 |
| v1 提交 07-11 | Ai2 [MAGNET v1](https://arxiv.org/abs/2407.08818v1) | Papers 具名。梯度驱动词表选择是否改变多语 fertility/任务取舍；另核同预算与原语种反侧、正式首公开。 |
| 07-16、07-18、07-24 | Mistral [Codestral Mamba](https://mistral.ai/news/codestral-mamba/)、[MathΣtral](https://mistral.ai/news/mathstral/)、[NeMo](https://mistral.ai/news/mistral-nemo/)、[Large 2](https://mistral.ai/news/mistral-large-2407/) | Mamba 状态路径与 Transformer 长上下文分开；NeMo 的 tokenizer 和上下文是另一个部署资产，不能共用基准。Mathstral/Large 2 若只有新 checkpoint 或榜单、没有可核机制差额则不升格。 |
| 07-29 | Mistral [发布档 Agents API 与 SDK v1](https://docs.mistral.ai/resources/release-notes) | 只查 API/SDK 的调用或状态契约，不从“发布”推出自治机制或首个模型。 |
| 08-01 | BFL [成立公开与 FLUX.1](https://bfl.ai/blog/24-08-01-bfl)、[dev 元数据](https://huggingface.co/api/models/black-forest-labs/FLUX.1-dev) | flow matching、混合 block、guidance/distillation 与 pro/dev/schnell 分发和许可。dev repo 创建 `2024-07-31T21:13:44Z`，不代首公开权重。同日官网“以后发技报”不是技术全文。 |
| 08-02 | Sakana [EvoVLM-JP 多图后续](https://sakana.ai/evovlm-jp/) | 同核合并不重列；仅核多图能力是否有单图/同架构的独立差额、日期与制品。 |
| 08-12 | Ai2 [Digital Socrates](https://allenai.org/research?o=90) | 用原卡直达解释评估工具，只分开解释 critique 与答案得分；若没有可复查的评价差额，不凭命名入选。 |
| 08-20 | METR [目录中的 Vivaria](https://metr.org/research/)、[平台文档](https://vivaria.metr.org/) | 仅路由通用评估运行、环境、日志和任务分离；当期文档/制品另核，不用现行实现代 2024。未打开相邻攻防任务。 |

## 9～12 月：具名入口

| 官签／原始时钟 | 机构／原件 | 可能的技术差额及停止点 |
| --- | --- | --- |
| 09-04 | Ai2 [OLMoE](https://allenai.org/blog/olmoe-an-open-small-and-state-of-the-art-mixture-of-experts-model-c258432d0514) | 稀疏专家的总参数/每 token 活跃参数、训练成本与公开数据/配方分别核，固定当期来源。 |
| 09-17 官博；早期制品 | Mistral [Pixtral 12B](https://mistral.ai/news/pixtral-12b/)、[HF 早期确版](https://huggingface.co/mistralai/Pixtral-12B-2409/tree/a9da202d8e3192195835f077c43435c8b22545ab) | 原生变分辨率带来变长视觉 token，需与输入预算分开。HF repo 创建 `09-11T18:11:16Z`；[历史](https://huggingface.co/mistralai/Pixtral-12B-2409/commits/main)最早可见 `09-11T18:19:38Z`（BJT 09-12），该树已含 `consolidated.safetensors` 和 `params.json`，不只是空壳，但仍待可核的同期公开证据。09-17 API/官博不重报已采用模型。 |
| 09-25 | Ai2 [Molmo/PixMo](https://allenai.org/blog/molmo) | 数据采集与多模态读出分核；开放 weights/data 的事件、论文和后来卡另计，不用现页改过的模型状态反推。 |
| 10-02 | Ai2 [OLMo checkpoint 训练动力学](https://allenai.org/blog/investigating-pretraining-dynamics-and-stability-with-olmo-checkpoints-ece6f0c4947a) | 针对已有训练轨迹提出可诊断假设；区别 checkpoint 观测、压力实验与安全收敛，不重列 02-01 OLMo。 |
| 10-02、11-06 | BFL [FLUX1.1 与 API](https://bfl.ai/blog/24-10-02-flux)、[Ultra/Raw](https://bfl.ai/blog/24-11-06-ultra) | 核推理服务版本、分辨率与输出模式边界；API 可用/厂商快不代底层机制或等条件时延。若没有足够对照和新接口不强行入选。 |
| 10-09 发布档 / 10-16 官博 | Mistral [Ministraux](https://mistral.ai/news/ministraux/)、[发布档](https://docs.mistral.ai/resources/release-notes) | 两种原始日签分列；8B 的交错窗口与 3B 分开，论文/权重/服务支持、标称 128k 与当期 vLLM 32k 实际限制分别验。 |
| 10-11、11-29 | Prime Intellect [INTELLECT-1 开训](https://www.primeintellect.ai/blog/intellect-1)、[完成发布](https://www.primeintellect.ai/blog/intellect-1-release) | 开训计划不冒充发布；完成材料核弹性跨站点组、本地 FSDP2、live checkpoint 与通信量报告，不把协议节省当固定拓扑下吞吐或恢复保证。与 OpenDiLoCo 共用机制去重。 |
| 10-28 | Ai2 [Hybrid preferences](https://allenai.org/research?o=90) | 分派人/模型标注而非单一固定标签源；后续只看路由决策、成本与质量是否有受控差额，不扩展到整榜。 |
| 10-31 | Physical Intelligence [π₀ 初次官发](https://www.pi.website/blog/pi0)、[论文 v1](https://arxiv.org/abs/2410.24164v1) | 视觉语言 backbone + 连续动作专家/flow、跨机体数据与动作块；实际硬件节拍、模型频率和执行闭环分别验。2025-02-04 [代码/权重](https://www.pi.website/blog/openpi) 是另一次发布；不用现链 PDF 代 v1。 |
| 11-06 发布档 / 11-07 官博；11-18 官博 | Mistral [批 API](https://mistral.ai/news/batch-api/)、[Pixtral Large](https://mistral.ai/news/pixtral-large/) | 批处理作业接口区别于服务引擎 batching；发布说明两日不同，另核 11-06 的 `n`、惩罚与温度语义。Pixtral Large 只在视觉容量和发布契约有独立差额才推进。 |
| 现页 11-01；URL 11-21；制品库 11-20 UTC | BFL [FLUX.1 Tools](https://bfl.ai/blog/24-11-21-tools)、[Fill](https://huggingface.co/api/models/black-forest-labs/FLUX.1-Fill-dev)、[Redux](https://huggingface.co/api/models/black-forest-labs/FLUX.1-Redux-dev) | Fill 与 Canny/Depth 条件、Redux 图像变体是不同条件路径；**公告归周待定**。四个库的创建戳仅 `11-20T19:45:33Z`～`19:47:13Z`（BJT 11-21）；Fill/Redux 提交 API 401、GitHub 限时切片 403 rate limit，没重试或绕过。当前日签和 slug 都不能单独解决冲突。只待发布方同期开信、可定日公告/公开的上传原件。 |
| 11-21 官博；v1 提交 11-22 | Ai2 [Tülu 3 技术说明](https://allenai.org/blog/tulu-3-technical)、[论文 v1](https://arxiv.org/abs/2411.15124v1) | SFT、DPO、可验证奖励分别核；数据和模型资产与论文首公开两钟，不把后来 405B 结果归进此窗。 |
| 11-22 | METR [RE-Bench 公开评价](https://metr.org/blog/2024-11-22-evaluating-r-d-capabilities-of-llms/) | 仅使用人类与模型的预算/尝试分母、评分有效性；不打开或转述任务操作及高风险细节，也不把高分当普遍自主能力。 |
| 11-26 | Ai2 [OLMo 2 模型、数据与训练公告](https://allenai.org/blog/olmo2) | 两阶段语料与稳定性对照可出差额；确版只用当期说明与资产。当前页追链 [2501.00656](https://arxiv.org/abs/2501.00656v1) 是次年论文，不能把其中新增消融回灌 11 月。 |
| 12-02 | World Labs [Generating Worlds](https://worldlabs.ai/blog/generating-worlds) | 浏览器中可导航、回看时的场景一致性是公开原型线索；页面没展开正式训练/表示，不用后续 Marble 或 2025 RTFM 补 2024。 |
| 12-03、12-10 | Sakana [CycleQD](https://sakana.ai/cycleqd/)、[NAMM](https://sakana.ai/namm/) | CycleQD 取参数合并、种群多样性和保留能力的普通实验，不看高风险任务；对照早期论文是否同核。NAMM 核学习型 KV 保留与固定规则、迁移/容量/效率条件，不外推到任意模型。 |

## 16 家目录实际范围与恢复点

| 来源 | 入口、实际切片与停止 | 覆盖和恢复条件 |
| --- | --- | --- |
| SRC-MISTRAL | [News 根](https://mistral.ai/news/)为 100 项新目录；[可见旧切片](https://mistral.ai/news/?category=Solutions)实际仍返回混合类别，含 2025-01-13、2024-11-18 至 02-26、及 2023-12-11 夹点，不把该参数声称为真正分类过滤。[Release notes](https://docs.mistral.ai/resources/release-notes)从 2025-01 读至末尾 2024-01-11，补到 01-16/03-28、05-23、07-29、11-06 的接口变更。 | 已检查这两个公开档及上表直达；新闻档显示的 2024 尾卡为 11-18，不能称未公开其它权重。若跨周只恢复对应原始发布或确版 artifact，不用当前 Help/API 描述代历史。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)的真实 `GET year=2024` 用公开表单入口取得 200，年页 1–10；按 `q=language model` 读 offsets `0/10/20/30` 到 31–40（尚有 next `40`，任务边界主动停）。`language model pretraining`、`language model evaluation`、`post-training`、`multimodal`、`robotic` 定点各一页，没有下一页。另走 [Research 81](https://allenai.org/research?o=81) → [90](https://allenai.org/research?o=90) → [99](https://allenai.org/research?o=99) → [108](https://allenai.org/research?o=108)，82–117，从 2025-01 至 2023-12-31 边界停止；确认 108 是实际 Next。 | 已检查过滤后的 Papers 索引和 Research 公开卡；Papers 只给收录年份，不保证逐日公开层。像 BTR (`2310.01329`) 和 Self-RAG (`2310.11511`) 的后续收录不重置 2023 早稿；Paloma、Unified-IO 2 同理须先核早稿，不自动纳入。若要从候选索引定日报日，只补相关原件公告：不把宽列表或 2024 发表年当任务队列。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)底部最早 2025-05-29；[Blog](https://bfl.ai/blog)当前首屏无 2024。用官方 [sitemap](https://bfl.ai/sitemap.xml)中 `/blog/24-` 找到并打开四页：08-01、10-02、11-06、`24-11-21-tools`（日签冲突见上）。[Careers](https://bfl.ai/careers)标成立年份 2024，[08-01 原文](https://bfl.ai/blog/24-08-01-bfl)明确为公开启动和首个公开模型套件。 | 08-01 前这条**公开发布线**未启动；不把公开起点声称为精确注册日。启动后仅补回可列出的四个官稿，Research 本身没有 2024 历史分组。未闭缺口：FLUX.1 Tools 归周与可定日同期目录，不能记成全范围零。 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) → [Research](https://www.pi.website/blog)，读到末项 2024-10-31 π₀，向后相邻 2025-01-16 FAST、02-04 openpi；检查初发页及 v1 身份。 | 目录支持这次首个 generalist policy，未给早期机构/全部项目的公开起点；10-31 前不写不适用或零。恢复材料为同期可定日机构公告/论文链接；不把作者在别处的数据集倒算成机构首发。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog)的 Research 最旧卡是 2024-12-02，下一卡 2025-09-16；News 有 2024-09-20 链出及创始人 05-16 演讲，用 [官方 About](https://worldlabs.ai/about)校组织身份。 | 一条可核 2024 技术演示；05-16 为个人外链，不当机构论文或成立证据。更早官方技术档未恢复；只接同期原件，不靠后版产品反推。 |
| SRC-SSI | [官网](https://ssi.inc/)是启动/使命文案、版权始于 2024；[Updates](https://ssi.inc/updates)可见 2024-09-04 融资、2025-07-03 人事相邻，页底 Back，未见技术公告。 | 只证已存在和所见更新无技术差额；未取得带日期的原始启动页/2024 技术目录，不推精确不适用范围，也不扩到风险主题。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)显示 9/13 + Load more；同页公开 HTML 的卡片元数据可再夹到 2025-08-09，未见 2024 日签。[News](https://reflection.ai/news)转 [Newsroom](https://reflection.ai/newsroom)，首屏及公开 HTML 实际可提取的卡日期均在 2026；未取得 2024 列表。不打开风险正文。 | 历史缺口，不能按空目录写未存在。投资方 [组织记录](https://sequoiacap.com/companies/reflection-ai)只作为成立于 2024 的旁证，非技术来源或确切成立日。恢复需同期官方 blog/原始 release 的 2024 日期。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)首条明确 `2026-03-10 Official launch`，没有 2024 技术档。 | 对该公开项目 2024 不适用；不用成员前身项目替代。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)底部 2025-09-10 推理确定性；[News](https://thinkingmachines.ai/news/)止于 2025-10-01 Tinker。未取到官网带日期的最初成立／公开启动原件。 | 2024 该注册入口未提供可核历史；档最早可见不证明未存在。若要改判不适用，只接可定日的官方起点，不拿 2025 技术文档当前身。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)可见 2024 五条：04-23、07-01、07-11、10-11、11-29；向后相邻 2025-01-06 已越年且不打开；末尾 04-23。 | 已检查 04-23 到年末的官方可见页；07-01 compute exchange 只作商业可用线索，不自行扩展新机制。Q1 没有可定日范围内原件，不写不存在；只待更早同期官档。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)同一长页的 2025-01-15 / 2024-12-24 至 01-16 / 2023-07-07 About 夹界；筛英文/日文同日重复。仅从具名博文读取 [SakanaAI GitHub](https://github.com/SakanaAI) 的当期制品链接，不扫整组织。 | 已检查该切片；融资、补贴与领域应用不作技术候选，AI Scientist／Artificial Life 属范围外标题，不打开。12-03 CycleQD、12-10 NAMM 仅按上述单件筛选。若同核论文在更早周，保正文首公开并另验公告增量。 |
| SRC-RECURSIVE | [Recent Stories](https://recursive.com/)及 [Terms](https://recursive.com/legal/terms-of-use)可见 2026-05-12；其官网 [上线报道](https://recursive.com/updates/what-happens-when-ai-starts-building-itself)转录 2026 年公开走出 stealth，[初期技术原件](https://recursive.com/updates/first-steps-toward-automated-ai-research)标 2026-10-18。 | 这条公开发布线在 2026 才打开，2024 不适用；不以转载日补注册日，不打开其它科学应用。 |
| SRC-MIND-LAB | [注册入口](https://macaron.im/mindlab)重定向 `mindlab.im`；[Publications](https://www.mindlab.im/publications)与 [Updates](https://www.mindlab.im/updates)，后者止于 2025-12-01 `Introducing Mind Lab` 的原始机构公开入口。 | 以这条公开研究线的自我介绍为起点，2024 不适用；无组织成立精确日推断，不拿母机构作品填档。 |
| SRC-SAND-AI | [Research](https://sand.ai/research)止于三张 2025-04-21 卡：MAGI-1 技报、代码/权重、MagiAttention；[About](https://sand.ai/about-us)未标 2024 起点；只看 [GitHub 组织](https://github.com/SandAI-org)及 [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases)、[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 发布页，不从空结果挖主线。 | 未取得 2024 官方子目录；不把现存 2025 卡当历史零或公司不存在。需要当期官方研究日期/公开提交或原 release，届时只核具名事件。 |
| SRC-EVERMIND | [主页](https://evermind.ai/)的 EverCore 是现产品图谱；[官方 Blogs](https://evermind.ai/blogs)可见置顶/混排，最早定位 2025-11-18 EverMemModel、11-24/26 相邻。 | 2024 起点/逐日层缺，最早可见不证明未存在。只待同期 EverMind 自有研究/确版发布，不拿同名或母机构历史填空。 |
| SRC-METR | [Research](https://metr.org/research/)直表夹界为 2025-01-31 → 2024-11-22 RE-Bench 至 02-29 Task Standard → 2023-07-31；只打开任务标准的一般接口、Vivaria 平台及 RE-Bench 的良性比较。 | 已检查可见目录的普通评价切片。03-15 和 08～11 月的风险/自治材料只作目录排除，不取攻防、规避、恶意自主任务或实现；不把排除改称“零公开”。不以不同协议下的模型榜单计新机制。 |

归周提醒：待作者选择前，先在该周七份有效 Daily 定点查同族和公开日；未验标题线索不进入 §3。缺口只请求同一事件的同期官方档、公开精确制品或可核公告，不能靠当前站零结果消除。
