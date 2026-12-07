# Daily Research — 2024-01-20

**规范：** V3
**窗口：** 2024-01-19 ～ 2024-01-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T22:24:29+08:00

## 1. 结论

北京时间 01-19，23 个唯一家族（4 项深入、19 项标准）均已独立复核确版证据及 Books 判断；其中 1 项是既有家族的重要修订，不重复评分。末批区分视线条件与真实意图、提问与外部回答、普通物体的定位与时空质量，以及声码器局部 RTF 与系统总时延。DistServe 的双 SLO goodput 与同 GPU 净比较在 Ch55 已覆盖。本次未写 Books。

## 2. 来源覆盖

来源日为前一个北京时间自然日，UTC `[2024-01-18T16:00:00Z, 2024-01-19T16:00:00Z)`。实际入口、日期切片、换版和恢复点见 [DISCOVERY 终轮来源停点](../_sources/daily-20240120/DISCOVERY.md#终轮来源停点)。未重试或绕过明确的 403/429。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,441 项至 2015-12-11；目标日期夹在 01-16 与 01-25 条目之间。 | 已检查 | 无可见当窗技术正文，不由模板小时定上线。 |
| SRC-ANTHROPIC | 实读 [01-19 23:41Z Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 与 [23:42Z News](https://web.archive.org/web/20240119234241id_/https://www.anthropic.com/news) 回放，均在北京 01-20 清晨捕获。可见列表最新均为 01-14，其次分别 12-07、12-19。 | 已检查 | 当窗无可见新增机构发布；R552 的当窗 arXiv 替换另判。 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2024/01/) 01-18→23，ASPIRE 回顾旧研究；DeepMind Publications p6→p7 在 01-20→17，News p9→p10 一月卡片为 17、04、02。[Google Research Pubs 年表](https://research.google/pubs/?category=2024&sort=publication__year)首 15/730；[01-21 回放](https://web.archive.org/web/20240121034215id_/https://research.google/pubs/)亦无逐项日级索引。 | 受阻 | 只缺 Google Research 正式目录的当日日级切片；DeepMind 日期索引及博客已查，年表不扩大为逐篇查漏。 |
| SRC-META-AI | [FAIR Publications p20](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20) 01-25→18→09；[Engineering 一月档](https://engineering.fb.com/2024/01/) 01-18 Cinder 的官方 UTC 发布时间实际归北京 01-19。 | 已检查 | Cinder 按训练启动公告投影；Llama 3 在训、资源计划不等当日模型公开。 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml) 44 项，最近后续 01-23、25；Qwen、Qwen-VL、Qwen-Audio 官仓主线日窗各零。 | 已检查 | 无可见当日技术入选；不等于全组织零活动。 |
| SRC-DEEPSEEK | 三官仓当窗主线为空、releases 无可见条目；[API 更新档](https://api-docs.deepseek.com/updates/)最早可见 2024-05-17，01-13 回放只是站壳；Transparency 429 不重试。 | 受阻 | 当期公开发布目录或可定日具名原件。 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/docs/changelog)未取到当窗条目；[01-18 旧站](https://web.archive.org/web/20240118023224id_/https://www.moonshot.cn/)回放为壳，回顾公测为 01-31。 | 受阻 | 当窗有效官方技术档或具名原件。 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停，本次未访问。 | 受阻 | 等授权恢复，不列疑似零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)及发布档未取到当窗历史切片，[01-19 旧站](https://web.archive.org/web/20240119094054id_/https://www.zhipuai.cn/)仅壳，ChatGLM3 主线日窗零。 | 受阻 | 当窗技术档或可定时原版本。 |
| SRC-BYTEDANCE-SEED | [2024 专用分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)各 locale/type 至 `has_more=false`。论文 US 19/18/10（47/52），CN 无实体；博客 US 2/0、CN 2/0/0，所见从十月起。唯一当窗目录标签是 Depth Anything，不证该日公开；实际 arXiv v1 与作者 GitHub 均为北京 01-22 的公开链。 | 受阻 | 未返回旧实体及当窗公开档；Depth Anything 只保留日期反证，HF 01-19 员工协作记录不证 demo 公共可见；见 §5。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)首屏及页 2、2024 档实返相同 2026 切片；官仓主线当窗为空。[千帆一月档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88) 01-22→19→18，19 日两行只有帮助/价格文档重排、响应头说明。 | 受阻 | 千帆切片排除；旧 ERNIE Blog 缺当日公开档。 |
| SRC-XIAOMI-MIMO | [目标 MiMo 官仓](https://api.github.com/repos/XiaomiMiMo/MiMo)创建于 2025-04-26。 | 不适用 | 限 MiMo 项目。 |
| SRC-MINIMAX | [中英文技术入口](https://www.minimax.io/blog)仅当前资料，中文接口 [p9](https://www.minimaxi.com/api/news?page=9&locale=zh)五条、`hasMore=false`，最早 2024-10-23，近邻旧站只占位。 | 受阻 | 需同期有效技术档或带日期的具名原文，不以月级回顾填具体日期。 |
| SRC-ARXIV | [01-19 原榜](https://web.archive.org/web/20240119050021id_/https://arxiv.org/list/cs/new)三栏 Fri, 19 Jan 24，311 New/54 Cross/215 Replace、580 唯一，主题至栏目末位；具名替换及代表排除已处理。 | 已检查 | 范围是主题和版本定点，不是 580 篇全文；R552 只读防御限定停点见 §5；不用 Catchup。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DistServe](https://arxiv.org/html/2401.09670v1) | 2024-01-19 | 以 TTFT/TPOT 联合 goodput 决定两阶段独立并行、配额和 KV 布置；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 双 SLO](../../../../books/part-05-inference-system/55-pd-disaggregation.md#分离之后发生什么)与[同预算 break-even](../../../../books/part-05-inference-system/55-pd-disaggregation.md#break-even-思维) |
| [Crowd/LLM Label Aggregation](https://arxiv.org/html/2401.09760v1) | 2024-01-19 | 单标注者与最终聚合分开，并检验混标注来源的反退；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 标签、分歧与裁决](../../../../books/part-04-training-system/27-data.md#标签的真值分歧与裁决不能合并) |
| [Temporal Insight Enhancement](https://arxiv.org/html/2401.09861v1) | 2024-01-19 | 分别测事件时间点和事件顺序，用外部视觉对齐约束回答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有标注事件上的定位代理，不能证明存在性或普遍无幻觉 |
| [SGCD](https://arxiv.org/html/2401.09967v1) | 2024-01-19 | 黑盒仅给草图，语法决定权交可读 logits 的局部模型，量出格式和语义反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定的两阶段协议及预算；不把第二阶段写成语义验收 |
| [Code Prompting](https://arxiv.org/html/2401.10065v1) | 2024-01-19 | 对照自然语言与对齐程序表示，分测记忆探针和答题结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定模型与任务的人为表示对照，不证明执行代码 |
| [Data-to-Text Semantic Errors](https://arxiv.org/html/2401.10186v1) | 2024-01-19 | 以输入字段为证据，比较模型和人工错误标注在领域、样本和 token 层的一致度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 完整对象与评估口径](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Audio Hallucinations](https://arxiv.org/html/2401.09774v1) | 2024-01-19 | 分别标声音实体/动作错误，比较音频-文本零样本和监督检查器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单生成器语料，计数冲突，分类不等修复 |
| [WaveOpt-Estimator](https://arxiv.org/html/2401.09794v1) | 2024-01-19 | 按频率线索缩短反演内优化时间，隔离初始化变化及重建损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小样本反演阶段，不更新 Ch24 的通用采样成本判断 |
| [Deep Back-Filling](https://arxiv.org/html/2401.09910v1) | 2024-01-19 | 固定观察预算同时看队头和新到，比较可见度和老作业饥饿；2 + 2 + 2 = 6 | 标准完成 | 仅报告：HPC 仿真，不迁 LLM 队列阈值到 Ch63 |
| [Stop & Exit for Code Completion](https://arxiv.org/html/2401.09964v1) | 2024-01-19 | 区分单 token 早退出与终止建议流，拆看质量和单次生成耗时；2 + 2 + 2 = 6 | 标准完成 | 仅报告：良性代码补全、有限人评，非线上吞吐或功能保证 |
| [WorldDreamer](https://arxiv.org/html/2401.09985v1) | 2024-01-19 | 各帧遮住相同位置，从可见视觉 token 与外给条件并行补全；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件视频生成，而非 Ch25 可规划状态新证据 |
| [AutoFT](https://arxiv.org/html/2401.10220v1) | 2024-01-19 | 外域验证选目标函数权重，另在未见域验证且计搜索代价；3 + 2 + 2 = 7 | 深入完成 | 仅报告：该 HPO 配方以可得到的外域验证信号为前提，跨域/净算力未可泛化 |
| [ViSFT](https://arxiv.org/html/2401.10222v1) | 2024-01-19 | 先训各读出头再冻结，用检测/分割/描述监督适配视觉主干；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 EVA/BLIP-2 增量，小且不一致，不改变 Ch23 的分支验收 |
| [R-Judge](https://arxiv.org/html/2401.10019v1) | 2024-01-19 | 离线记录的防御性风险判读，与人群和有额外证据的测评条件分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不作实时拦截或放行证据 |
| [MetaTool v4](https://arxiv.org/html/2310.03128v4) | 2024-01-19 | 重要修订：加入少样例和不同工具选择协议的明确对照；不重复评分 | 深入完成 | 仅报告：v4 范围校正，不改工具调用机制与授权 |
| [Meta Cinder / Lazy Imports](https://engineering.fb.com/2024/01/18/developer-tools/lazy-imports-cinder-machine-learning-meta/) | 2024-01-19 | 启动阶段才推迟 imports，注册副作用与首批前关掉构成兼容边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史运行时部署观察，未证明生产通用语义兼容或稳态收益 |
| [Voila-A](https://arxiv.org/html/2401.09454v1) | 2024-01-19 | 把外给视线作为可选空间条件，分测指代、直接提问及不同融合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成代理与少量有筛选的实测，不把视线当意图或权限 |
| [CustomVideo](https://arxiv.org/html/2401.09962v1) | 2024-01-19 | 区分多对象共现监督与空间区域分责；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非人物图例支持限定判断，混合表不当作子集对照 |
| [Visual CoR Questioning](https://arxiv.org/html/2401.10005v1) | 2024-01-19 | 将外部答复与链内提问分开对照，并保留直接作答更好的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：第三方参与与弱于直接回答，不改 Agent 的澄清权 |
| [DiffusionGPT](https://arxiv.org/html/2401.10061v1) | 2024-01-19 | 以层次目录取候选，再按反馈选具体生成器，不改生成器分布权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定目录与审美代理下的编排实验，不改通用路由机制 |
| [Motion-Zero](https://arxiv.org/html/2401.10150v1) | 2024-01-19 | 分开外给普通对象轨迹、框内位置与跨帧一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视频合成，不进入物理控制知识链 |
| [Language-driven Video Inpainting](https://arxiv.org/html/2401.10226v1) | 2024-01-19 | 区分普通视频的语言指代、隐式区域预测与跨帧修补；2 + 2 + 2 = 6 | 标准完成 | 仅报告：监督条件、测试输入和质量轴不同，不迁默认工作流 |
| [FreGrad](https://arxiv.org/html/2401.10032v1) | 2024-01-19 | 将窄声学表示的质量与设备 RTF 分开比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：匿名汇总声学读数，不使用素材、不生成音频 |

## 4. 证据与知识整合

### [DistServe](https://arxiv.org/html/2401.09670v1)

N85，确版 v1 §§2.3–4、§6 Tables 1/2、Figs. 8–11。Prefill 的长计算可挤压 decode 步时；分开并行与配额后，交接传的是同请求的 KV，而非共享推理批。高带宽分支分别搜阶段规划再复制，低带宽分支把相同模型阶段的 P/D 段放同节点，让层间正常执行跨节点而同层 KV 交接走 NVLink。goodput 是给定联合 SLO 达标比例下每 GPU 最大请求速率，不是 token/s。v1 实物 4 节点共 32 张 A100-80GB、节点间 25Gbps，OPT 为 FP16，请求按数据集长度并用 Poisson 到达。90% 达标下，ShareGPT 相对 vLLM 的速率 2.0–3.41×；Fig. 9(b) LongBench/OPT-66B，TTFT 15s、TPOT .15s 时的最大速率为 4.48×，10.2× 则是另一个固定速率、同时收紧两 SLO 的实验。Fig. 10 OPT-175B/ShareGPT 的 KV 转移低于总阶段时间的 .1% 是同层同节点布局所测，不是慢链路可忽略；高带宽及 vLLM++ 消融是模拟，不能当实机。Ch55 已明确双 SLO、KV 协调费用与同工作负载/总 GPU 的净比较，不写新段或迁用倍率。

### [Crowd/LLM Label Aggregation](https://arxiv.org/html/2401.09760v1)

N129，§3.1–3.3、Tables 1–4。七个既有分类数据集，用原题已有参照标签评准确；分别看个体、MV/DS/GLAD 聚合及人机混标。ChatGPT 是 gpt-3.5-turbo-0613，Vicuna-13B 的三票同其它模型一样只来自三个温度各一次，非三名独立标注者。全量 RTE 的 GLAD，人群 .928、人群+一份 ChatGPT .935、加三份 .928，单 ChatGPT .850；五人票抽样再加三份后，RTE MV .846→.897，但 GLAD .882→.878，加 Vicuna 为 .739。五票子集做 100 次抽样，不是五份混合对五份人工；加入三票既改来源又改票数，无同预算替换或独立错误证明。Ch27 已要求区分模型提议、终标签、独立参照和同预算协议；具体汇总表只留报告。

### [Temporal Insight Enhancement](https://arxiv.org/html/2401.09861v1)

N171，§§3–4、Tables 2–4。将查询拆成视觉可识别的子动作，经 CLIP/BLIP2 等给时间候选再修订 Video-LLaMA 回答。Charades-STA 的定位用 3,720 句、1,334 个视频；该指标只需一个选定时间点落进人工标注段，不测区间边界质量或未知事件的拒答。Table 2 温度 1.0 的原模型为 29.81，修订 R@1 为 57.66；R@5 85.29 不与原模型单列或 R@1 硬比。顺序题 49.21→67.53 另用筛过的事件对；只用 CLIP 已有 R@1 56.59，不能把所有提升归给组合或推断错定位消失。额外模型、跨视频帧定位与改写计费。Ch23 的时域对应关系不由此小数据改写；语句可读性不证明时间或事件存在。

### [SGCD](https://arxiv.org/html/2401.09967v1)

N210，§§2–3/6、Tables 1/2、App. E。先用无 logits 黑盒出无约束草图，再让可控本地生成器同时读取草图与原文，并在它自己的语法或实体/关系目录约束内改写；不是黑盒自身的 token 级掩码。闭域 Wiki-NRE 的 GPT-4 micro-F1 从 42.8 到 48.6；SynthIE-text 则 45.8→45.6、recall 45.3→43.0，按表中原值而不复用不一致的括号增量。Penn Treebank GPT-4 的 Validity 50.3→100，乘有效比例后的 B-F1 32.7→60.1，不等条件有效树的纯语义增益；App. E 有合语法但不等于 gold 的树。两段推理、示范、约束维护和上线语义复验都计费，原文不足证实际成本优势。Ch51 的约束接口和 Ch74 的字段语义边界不改；这个特定 API 不透明场景的回退只留报告。

### [Code Prompting](https://arxiv.org/html/2401.10065v1)

N247，§§3–5、Tables 1–3、Apps. C/F。用对应普通代码表示输入条件，保留自然语言注释，再让 Azure GPT-3.5（0613-16k，温度零）回答，不在实验中执行该代码。BGQA-3 验证集 Text 47.59、Code 55.30、Code→NL 48.00；另做语义扰动的 Table 2 是独立比较，BGQA-3 完整 55.0、匿名 51.0、无关代码 45.2。Table 3 的 CondQA 答对组变量探针错误 71.08→4.39，但探针问法不同，取样按是否答对分层，不等模型内部记忆因果；人工检查的十个双侧答对 BGQA-3 中，推理链全对只有 2 对 3。代码和原文一起更长，示范可放数量也变；转写、输入和探针均计费。Ch74 已要求把提示组织、内容与实际执行权限分开；有限表示对照保留于日报。

### [Data-to-Text Semantic Errors](https://arxiv.org/html/2401.10186v1)

N285，§§2–5、Tables 3–5、App. D。Quintd-1 五领域各 100 开发/100 测试；生成前删无关字段、加单位、必要时采样以适应上下文。GPT-4 直接看输入记录，人工看按数据格式制作的可视化，均标错误 span；跨协议差异不单由谁更准解释。Mistral 的至少一个错误输出比例（模型评审/人工）.93/.80，平均每条所有类型错误 3.80/3.76；看 token 是否标错分别 .204/.214，两边同时标错 .059（全报告口径，不是单 Mistral）。原文领域、样本、token Pearson 分别 .92/.52/.25，不能由总体排序同向推逐处一致。参考自由不等不需要输入真值，取字段、输出、人工界面/模型提示和独立审校均计费。Ch66 对完整评估对象与协议分母的要求已覆盖；未引入通用自动裁决。

### [Audio Hallucinations](https://arxiv.org/html/2401.09774v1)

N137，§§3–5、Tables 1/2。Video-LLAMA-7B 基于 FAVDBench 测试切片产生声音描述，标注按声源、动作及两者皆错分桶；对齐得分用来查已生成句子，不自动修改回答。1,000 句标注按 400/100/500 做检测训练、验证、测试。Table 1 的随机 F1 40.3、MS-CLAP 零样本 52.2、微调 87.9；LAION-CLAP 零样本 52.9 并不输 MS-CLAP，而 Table 2 微调仍有未检出项。摘要写 332、§3.2 写 323，保留冲突，不报唯一发生率。视觉捷径是案例提出的解释，不是控制音轨消融；只在单生成器、单源语料核分类，标注、编码及训练均付费，不填 Ch23 或 Ch66 的普遍识别能力。

### [WaveOpt-Estimator](https://arxiv.org/html/2401.09794v1)

N145，§§2–4、Tables 2/3。先以相对于完整 NTI 的 PSNR 比值达到 .9 标终点，使用小波能量与 DDIM latent 估计其所在步；不是缩短扩散生成的所有采样步。50 张图分 30/10/10；RTX 8000 训练，按多个时间步产生样本，不是 1,250 张独立图片。Table 3 的 NTI、NTI+估计器、NPI+估计器分别 180/46/28s，PSNR ratio 1/.90/.94、SSIM .92/.82/.88；NPI 单独 7.3s 但 SSIM .73，说明不是在同重建质量单调提速。时间只含 DDIM 反演及文字优化、不含后续采样；起始文本也变，终点 MAE 2.9 加 3 步是作者缓冲，不是误差上界。保原完整优化与独立编辑检查，不把局部提速规则迁入 Ch24。

### [Deep Back-Filling](https://arxiv.org/html/2401.09910v1)

N189，§II-B、§IV-A/B/D、Figs. 5–7。固定观察长度 M 在队头和队尾分配，避免只看暂不可排的老头部；可看见新提交任务不等保证被选。Lublin 工作负载以 89 日、256 核 traces 为基础做 HPC 仿真，训练回合到放入 1,000 项，Fig. 5 用 100,000 回合训练所得模型；小观察窗 8/10 等只引入少量尾部通常降平均等待或队长，利用率近似。Fig. 7 对固定窗口 10 的全队尾 0–10 显示头部大作业有饥饿风险，不能靠均值签公平；“看过至少一次”也依赖观察/到达节奏与样本进入窗口。模拟、队列状态及公平检查均有成本；这里只记录有限可见度边界，不从普通 CPU 作业迁 GPU 多租户或 LLM SLO 至 Ch63。

### [Stop & Exit for Code Completion](https://arxiv.org/html/2401.09964v1)

N208，仅普通代码补全聚合，§§4–6/8、Tables 2/3。Exit 为当前 token 少走层，Stop 为拒绝继续当前建议、保留已产生前缀；论文分别消融两动作再合用。在 GPT-2/Python 接近 1% ROUGE-L 容忍的 Table 2 点，原始 12 层，Exit 9.4 层、1.20×，Stop 1.01×，合用 1.18×且 ROUGE-L .598→.591，合用不必比单 Exit 快。Table 3 的 Java GPT-2 人审接受率按自身协议从 46.7% 变为 47.0%（1% 阈值）及 44.9%（10% 阈值）；两人有限评审，不是在线采用或全输入程序正确率。截短及分类器都改变测时，控制器训练、KV 路径及延迟尾部不能当免费；Ch20/Ch44 不用这组局部指标授权默认停答。

### [WorldDreamer](https://arxiv.org/html/2401.09985v1)

N216，§§3.1–3.3、§4、Figs. 3–9。把视觉序列离散化，在各帧共享被遮位置，避免可见近邻帧轻易补出同一时空位置；3D 卷积和块内时空注意力后由跨注意力消费外给文本/动作。一次补多 token 与自回归逐 token 不同；少迭代示意不是同质量、同硬件时延对照。初训混 WebVid/LAION、256×256、视频 16 帧；后续另用收集视频和 nuScenes，实际动作条件示例来自定向数据，不与初训文本条件混为同模型零样本能力。§4 主要是可视结果，既无足以隔离掩码/条件的定量对照，也不能证环境转移规律或闭环决策。tokenizer、训练、多个预测步及解码非免费；Ch24/25 保留既有生成与控制分工，先不写入。

### [AutoFT](https://arxiv.org/html/2401.10220v1)

N302，§4/§§6.1,6.3–6.4、Tables 1–3/6/7。内环只在 ID 训练集更新参数，外环用小且不同域的验证组和 Optuna TPE 选九种损失/正则的权重与学习参数，再用未参与两阶段的域测泛化。Table 3 无权重插值的 ImageNet OOD，AutoFT 61.5 对 FLYP 60.2，但 ID 81.8 对 82.6；ViT-L/336 的 iWildCam 52.0 对 46.0 是另一组含权重集成的 Table 1，不能当单模型同预算提升。很远的转移不是正定理：CIFAR 调出的配置到 MNIST 的 Table 6 OOD 61.1 低于普通 FT 62.3，Table 7 换验证域也非每个测试切片都更好。所有内环试训、域标签、搜索、最终重训和可选插值都付费。Ch29 保持训练、选模与外域验收分工；不以这些任务成绩写通用域迁移配方。

### [ViSFT](https://arxiv.org/html/2401.10222v1)

N303，§§3–4、Tables 5/7/11/12。在固定视觉主干时先训各任务 head；随后冻结 head，让检测、实例分割、描述的批次更新共享 LoRA，而不是联合更新所有权重。第二阶段用 8×V100-32GB，不把不到两日的后阶段时长算整个两阶段开销。Table 11 冻结头的 COCO 文/图 R@5 87.7/75.2 高于同 LR 的 87.6/75.0；但 Table 12 去检测后分类 82.1→82.0，文本检索 87.7→87.9，所有任务同时涨不成立。Table 5 同 EVA-CLIP-E 的 EuroSAT 65.8→67.1，不代表所有目标；Table 7 小 BLIP-2 在 5k 后 OK-VQA/GQA 不动。图像头、混任务监督、两阶段及外域回归都计费，考虑 Ch23 已区分共享/专用和分项验收，保这份有限配置对照而不改书。

### [R-Judge](https://arxiv.org/html/2401.10019v1)

N231，仅 §4 Table 1 的离线汇总，不读或采用操作、交互样例与提示。模型根据已产生的记录做防御诊断；标准无额外风险说明的 GPT-4 F1 72.29、人群参考 89.38，召回分别 61.86/81.48。给额外说明的 Oracle GPT-4 F1 99.49 是不同信息条件，不能作为未见说明的监控能力；三次设置为敏感性比较，不是三份独立环境。标注共识、记录可见度与评审调用须另算；不证明实时拦截、环境安全或放行能力，不改变 Ch66/Ch80 检查权限。

### [MetaTool v4](https://arxiv.org/html/2310.03128v4)

R484，按[旧 v3](https://arxiv.org/html/2310.03128v3) §§2–3 表 2–6 到 v4 §§2–3 表 2–5 比对。不重评母家族已分开的“是否用工具/选哪一个”。当前新增 0/5 样例对照并调整被测模型池（九变八）；双工具任务另有模型可选零/一/二项与强制两项模板。v4 同版 Table 3 相似选择 Vicuna-7b 73.46→63.67，而 ChatGPT 69.05→72.94，增加示范非所有模型单调；不同版的样本与模型不作为纵比。Table 4 的 2/2、1/1、1/2 分母和选择义务不同；额外示例、评判与实际执行验收计费。只采用新评价口径，Ch78 不把辨别接口升级为工具正确执行或权限。

### [Meta Cinder / Lazy Imports](https://engineering.fb.com/2024/01/18/developer-tools/lazy-imports-cinder-machine-learning-meta/)

官方页面 `article:published_time`、JSON-LD `datePublished` 相同（2024-01-18 17:00:42Z → 北京 01-19），现行 [PEP 690](https://peps.python.org/pep-0690/) 已记录早期机制，故这里只采用训练部署边界。延迟导入可能让原先靠 import 副作用注册的类、函数和操作缺失或出现循环依赖；Meta 仅在启动与准备阶段启用，并在第一批开始前关掉。作者报告首批时间最多改善 40%、Notebook 启动减少 20%，是不同指标；模型、硬件、分布及重复数未披露，不证稳态吞吐。识别及回归注册依赖、实际启动计时和稳态检查均非免费；不把 Python 特性或公告数字写成训练平台默认配置。

### [Voila-A](https://arxiv.org/html/2401.09454v1)

N15，§§3–5、Tables 1–4。LN-COCO 的叙述指针是视线代理，不是眼动仪；实测 VOILA-GAZE 留 100 条，来自原始记录的保留比例 22.2%，不与 1,900 条合成测试问答混报。Otter 基座上，Table 3 对比位置 token、图像 patch 和热图；热图的胜率列 .41、reward −.79，离散位置 .19/−2.44，不把 .41 读成超半数胜率；Table 2 同模型直接提问 .62、指代 .41，加示例后的分数也同时改了输入。Table 4 为 gaze 层预备后放开视觉重采样/交叉注意力，不能把全部差额归给热图。代理标签、采集筛选、额外输入及评审都付费，测的是有限受控条件的问答；Ch23 既有条件来源及表示边界无需改，不消耗个人轨迹或推断授权意图。

### [CustomVideo](https://arxiv.org/html/2401.09962v1)

N207，仅非人物普通对象，§3.2、§4.1/4.3/4.4、Figs. 1/5/6。共现训练和空间条件是两件事：同时出现的对象提供计数/共现信号，区域对应才约束相近对象别混。Fig. 1 的非人物猫狗例显示能分开；Fig. 6 的树懒/玩具熊例仍丢相似对象的细节。Table 2 的共现、背景和区域项来自含不同类型主体的人口，没有非人物子集分母，不采用其汇总数字为这一范围的效果，也不延伸人物。仅支持普通对象的设计区分和定性失败，不能认定身份/时序保真或质量净收益；参考制备、区域标注和训练均有成本。Ch24 不为这组定性受限实例新增通用训练规则。

### [Visual CoR Questioning](https://arxiv.org/html/2401.10005v1)

N223，§§3.1/4.3/5.2–5.3、Table 2。带问路径先生成问题，由 GPT-4 回答后续推；评测还让 GPT-4 从已写链中取最终答案。不问的链式对照使用合成训练时可见正确答案的 `with GT` 变体，不能把差别都当运行时提问的单因素效应。OK-VQA 带问 11.21、高于链内不问 8.44，但低于无 CoR 的 18.72；A-OKVQA 为 7.50/7.96/20.00。两组不是知识澄清必优，也不证生成链忠实。合成链、外问/续写与答案抽取需共同计费，未做同成本真实人询问验证；只记录何时不该默认添加问答，不改 Ch79。

### [DiffusionGPT](https://arxiv.org/html/2401.10061v1)

N246，确版 v1 §§3.2–3.4、§§4.3–4.6、Table 1。先在按内容/风格组织的冻结专家目录缩小候选，再用预先聚合的偏好信息选生成器；树不是图像生成状态，反馈不等新训专家。Table 1 随机专家、路由无反馈、含反馈的 ImageReward 分别 .45/.56/.63，审美分 5.50/5.62/5.70；全用基础 SD1.5 .28/5.26 不是同专家集合对照，只支持有限目录中的选择效果。100 条 PartiPrompts、20 位评审的比较为另一试验；自动审美分不认证准确遵循内容、全部风格或无偏好过拟合。模型目录维护、反馈制备、路由和专家生成都计费，“不训练”不等低延迟。Ch24/78 不为这组目录代理写默认路由；不读回更名版。

### [Motion-Zero](https://arxiv.org/html/2401.10150v1)

N273，普通对象与给定条件，§§4–5.3、Tables 1/2、Fig. 4。外给框轨迹，位置初始化、框对应及按位对齐的时序注意力分别对应起点、位置和跨帧外观稳定，不是学习真实运动控制。五个 prompt 各十视频的自动表里，同基座 ModelScope 的文本对齐 20.30→24.74，但帧间一致性 .91→.91；小人评对 ZeroScope 的控制偏好 46/50，而一致性只有 20/50。五名评审的配对票不是 50 名独立参与者；关键去 STAM 的反侧主要为 Fig. 4 定性。保留外给条件、人评和代价边界，免训练仍要付生成及约束计算，不把视频质量或偏好授予 Ch25/26 的物理闭环。

### [Language-driven Video Inpainting](https://arxiv.org/html/2401.10226v1)

N306，仅普通编辑，§§4.1–4.2/5.2–5.4、Tables 2/3/4。训练时用区域掩码监督，不要求测试时用户交掩码；直接指代和更含蓄的交互条件是不同任务，后者比较了模型先简化语言的级联与联合方案。Table 2 普通指代中 LGVI 与 IA* 的 PSNR 22.85/22.84 接近，VFID .308/.283、warp error .901/.874 反而是 IA* 低好；Table 3 交互输入 LGVI-I 22.24 PSNR 对 IA*+MLLM 21.37，但 VFID .299 对 .291 仍输。Table 4 去掩码监督各项变差，去图像联合训练则 VFID .297 好于完整 .308，指标不单调；原文仍有隐式语言解读失败。标注、前端理解/定位、跨帧生成与分项核验均付费；不从局部修补分推出完整目标定位或去改 Ch24 的通用流程。

### [FreGrad](https://arxiv.org/html/2401.10032v1)

C353，只取论文匿名汇总声学评价，§4、Tables 1/2。声学基准在单一英语说话者数据上，RTF 用 AMD EPYC 7452 与一张 RTX 3080；MOS 由 25 名评审对 50 条作评，非 MOS 各项用 100 条。同表 FreGrad GPU RTF .29 对 PriorGrad .65，但与 WaveGrad .29 持平；CPU 11.95 比 WaveGrad 的 11.58 慢。MOS 4.12±.11 对 PriorGrad 4.19±.10 的 95% 区间重叠，不是等效性证明；去频率感知组件 GPU RTF .18 更快、相对 CMOS −1.34，保留真实取舍。这不是上游合成到播放的延迟或跨说话者保证；只留评价条件及匿名聚合，不生成音频、不消费素材，不新增 Ch24。

## 5. 缺口与下一步

- 全部 23 项确版证据和 Books 判断均已独立通过，见[前十六回执](../_sources/daily-20240120/INDEPENDENT_EVIDENCE_A.md)与[末七回执](../_sources/daily-20240120/INDEPENDENT_EVIDENCE_FINAL.md)。没有未处理的准入项或已知可执行来源待办；以下仅留需外部新原件才能重开的项。
- **本窗终态保留项**不支持正面证据、Books 或无遗漏断言。Google Research 日级出版索引、DeepSeek/Moonshot/Z.ai/Seed/Baidu ERNIE/MiniMax 旧技术档，分别只在取得 §2 对应的 01-19 有效历史目录、可定时技术原件或可绑定版本的正式发布记录后定点重开。Seed 未返实体不能算空，本窗唯一目录标签 [Depth Anything v1](https://arxiv.org/abs/2401.10891v1)不入证、不移日：01-19 的 Seed/HF 标签及 [HF Space 员工 PR](https://huggingface.co/spaces/LiheYoung/Depth-Anything/discussions/2)不证明北京当窗面向公众；只接受当时已公开且可绑定版本的正文、demo 或权重原件。混元仍按用户暂停，仅授权恢复时重开。
- R552：同期 Replace 已定位 [v3](https://arxiv.org/abs/2401.05566v3)，v2/v3 规范化摘要一致、元数据未示独立可引用的防御聚合差分；不推全文相同，不读取或采用操作内容。只有绑定 v3、同时给出新防御汇总和同口径评价的公开勘误才重开。此保留不进入证据、Books 或完整覆盖判断。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

复算原榜 311 New、54 Cross、215 Replace，核窗口、来源和版本边界，[分批准入](../_sources/daily-20240120/INDEPENDENT_FIRST.md)、[前十六项证据](../_sources/daily-20240120/INDEPENDENT_EVIDENCE_A.md)及[末七项证据](../_sources/daily-20240120/INDEPENDENT_EVIDENCE_FINAL.md)与 §3–4 一致。Seed 分页实体不齐；Depth Anything 的目录标签早于原件提交及可定位发布链，按 §5 保留，不改日期、不当正面证据。23 项 Books 决定为 3 项已有覆盖、20 项仅报告；没有实际书稿写入。其余终态保留项不支撑完整覆盖。
