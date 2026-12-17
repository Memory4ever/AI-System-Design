# Daily Research — 2023-08-26

**规范：** V3
**窗口：** 2023-08-25 ～ 2023-08-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T17:07:00+08:00

## 1. 结论

本窗现有 17 个家族通过独立复核：原三项保留，新增六篇 New 小批、stat.ML 定点补查四篇、Qwen-VL 训练报告、DoReMi 与 AQuant 的实质修订、llama.cpp 的主线合入家族。Qwen-VL 当窗新增的是可复查的训练阶段与数据说明，不是权重首发；Code Llama 论文已在窗前公开，不重新计入。AQuant v3 更正了同组结果的位宽；检索消融表明有证据也可能弃答，增加投票反而可能错选。Ch63 补入 POLCA 的功率余量、低优服务器占比与尾延迟门槛，独立写后通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 重取 [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；本窗无条目，最近为 08-24 Scale 合作、08-28 Enterprise | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [新闻切片](https://www.anthropic.com/news?subjects=alignment)由 08-23 Bedrock 到 09-07 Claude Pro，无本日行；Research/News exact CDX 未恢复本窗回放 | 受阻 | 仅缺同期 Research 目录或可定日研究原件，新闻切片并非全机构阴性 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)的本日 [Perception Fairness](https://research.google/blog/responsible-ai-at-google-research-perception-fairness/)是既有标注、度量和产品项目综述，无新可核对照；[DeepMind 出版 p9](https://deepmind.google/research/publications/page/9/)跨 08-22/31 无本日条目，Google Publications 三个旧址 CDX 无本窗快照 | 受阻 | 已关闭具名博客；仅缺同期 Publications 日档或具体作者发布 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；目录第 25 页的邻近日标不显示同日新制品；Code Llama 在本窗 arXiv New 出现，Meta 08-24 正文不能重计 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-24T16%3A00%3A00Z&until=2023-08-25T16%3A00%3A00Z)显示 10、窗内 7，#242 确认合入；HF VL/Chat 当窗分别 3/2 个可见提交，分开卡片、训练稿和运行配置 | 已检查 | 限上述分支、两制品 history 与具名论文，不由提交时间反推首次制品公开 |
| SRC-DEEPSEEK | [组织早期仓库接口](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=5) 403，官方域 exact CDX 无窗内回放 | 受阻 | 等同期官网目录、作者制品原件或带发布日的组织切片 |
| SRC-MOONSHOT | [早期网站 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-24T16%3A00%3A00Z&until=2023-08-25T16%3A00%3A00Z)有效 ref，本窗 0 项、无续页；组织 REST 403，Kimi blog exact CDX 无回放 | 受阻 | 等同窗部署/博客记录或具名发布，空 ref 不代机构覆盖 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [ChatGLM2 主线 a4b197f](https://github.com/zai-org/ChatGLM2-6B/commit/a4b197fd236e412c0d715847d79aae5e55ae194e.patch)只改第三方吞吐数字；定点查引用项目有效 master 无本窗提交；机构 Research exact CDX 无回放 | 受阻 | 等本日机构研究档；第三方确版测量缺失，不作吞吐结论 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 11/11、无续页；type 2 接口成功但空，技术博客旧址 exact CDX 无回放 | 受阻 | 等带本日日期的技术博客原件，不将现接口空当历史阴性 |
| SRC-BAIDU-ERNIE | [千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)当日 ERNIE-Lite SFT+LoRA 和私有资源池仅平台开放；现仓有效分支本窗空，官方技术博客/百度 Research 旧址 exact CDX 无回放 | 受阻 | 等当日技术博客或具名作者正文，不从平台访问范围推训练机制 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)与中文博客旧址 exact CDX 无本窗快照，限当日站点补检未恢复具名技术稿 | 受阻 | 等同期日期切片或厂商技术原件 |
| SRC-ARXIV | [08-25 原榜](https://web.archive.org/web/20230825111559id_/https://arxiv.org/list/cs/new)三段共 504；已处理具名小批与分栏，另以 stat.ML 月榜/登记相交 12 条补查，跨来源同 ID 不重计 | 受阻 | CS 指定主题已处理；缺 stat.ML 同期独立榜尤其修订，以及 #436 的安全限定证据；现有切片不支持无遗漏 |
| SRC-LLAMA-CPP | 主线显示 25、窗内 18；用官方 PR JSON/`merged_at` 和确版 patch 核 #1087/#2760/#2772/#2773/#2267 | 受阻 | 源码合入已核；同窗 release 标签与资产未证，保留二进制缺段 |

[发现和本日恢复记录](../_sources/daily-20230826/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [POLCA v1](https://arxiv.org/abs/2308.12908v1) | 2023-08-25 | 常按额定峰值配电，推理功率分布可能留统计余量；联用遥测与限控改变机房配额，必须核尾延迟的代价；2 + 3 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 分层功率预算](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#power-budget-是分层资源契约)；只补余量条件与尾延迟，独立写后通过 |
| [VIGC v1](https://arxiv.org/abs/2308.12714v1) | 2023-08-25 | 仅语言 teacher 看不到真实图像细节；让多模态 teacher 生成再迭代纠正，改变合成指令的视觉证据来源；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29 复用局部正确 Prefix 时独立验证视觉依赖](../../../../books/part-04-training-system/29-sft.md#复用局部正确-prefix-时要独立验证视觉依赖)已分开视觉依赖信号与正确性判据 |
| [Qwen-7B C-Eval #242 评价确版](https://github.com/QwenLM/Qwen/pull/242#event-10193914858) | 2023-08-25 | 重要修订：评估脚本规范化之外还修改自由生成到多选标签的抽取，分数要与精确评分器版本绑定；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从模型名评分到-versioned-evaluation-object)冻结评分器身份，正文还区分同批原始回答重打分与首 token logits 协议 |
| [FedDAT v1](https://arxiv.org/abs/2308.12305v1) | 2023-08-25 | 联邦冻结底座保留私有 adapter，一个双 adapter 教师与可训练的共享 adapter 双向蒸馏，只上传共享 adapter；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定异构客户端分类人口下的本地计算与通信分工，不给隐私、总成本或跨机构部署结论 |
| [Selective Parameter Finetuning v1](https://arxiv.org/abs/2308.12462v1) | 2023-08-25 | 在连续视觉任务中分开选择更新层和稀疏参数，并同步看新任务、已学任务和预训练 holdout；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 CLIP 与 replay 的权衡，不新设通用稀疏层或比例 |
| [CALM v1](https://arxiv.org/abs/2308.12539v1) | 2023-08-25 | 把模板敏感性当测量协议的一部分，以受控改写量化偏差分的稳定性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具名模板族的代理评价，稳定分数不等效度或公平保证 |
| [Retriever–LLM Integration v1](https://arxiv.org/abs/2308.12574v1) | 2023-08-25 | 即使有 gold passage 仍会弃答；逐段融合把部分弃答转换成聚合错选，按需 fallback 是另一预算方案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单 Reader、短问答、特定 top-k 的可比边界，不据此设置 Ch76 线上默认 |
| [SayCanPay v1](https://arxiv.org/abs/2308.12682v1) | 2023-08-25 | 动作可行性和长程 payoff 单独建模，再按动作搜索，记录增益随任务和宽度变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真环境与现成技能库的成本/成功率变化，不作为执行安全条件 |
| [Instruction Data Generation Without Closed-Source Models v1](https://arxiv.org/abs/2308.12711v1) | 2023-08-25 | 从结果反生成指令，先抽取片段或对候选回读排序，使选择条件与单纯增加样本数分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定学生与两个评价口径下的合成数据边界，不采用全流程无闭源依赖或普遍质量结论 |
| [Qwen-VL v1 技术报告](https://arxiv.org/abs/2308.12966v1) | 2023-08-25 | 窗前卡片与制品已给推理分辨率、结构与主要能力；本窗补出冻结策略、分阶段视觉预算和 OCR/指代/图文 packing 的具体训练条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分阶段训练的历史实例；无配平消融，不能把能力提升归因于某一数据项或分辨率 |
| [AQuant v3](https://arxiv.org/abs/2208.11945v3) | 2023-08-25 | 重要修订：相同 GLUE 数值不再标 W4A4，说明高精度边界函数开销不能由低位主路径直接推断；不重复评分 | 深入完成 | 仅报告：历史结果口径更正与 V100 卷积测量边界，不作 LLM 低位推理验收 |
| [DoReMi v2](https://arxiv.org/abs/2307.00329v2) | 2023-08-25 | 重要修订：将依历史应保留/弹出的约束显式交给 LLM，并给具体例子；Alg.1 在 v1 已存在；不重复评分 | 深入完成 | 仅报告：约束生成的版更与模拟边界，不把旧检测收益归因于新约束生成，不能签实机安全 |
| [llama.cpp 当窗合入](https://github.com/ggml-org/llama.cpp/pull/1087) | 2023-08-25 | 一个实现家族内的后端、CUDA 位置语义、转换和 beam 接口事件；跨编译/执行/模型制品，不以合入证明二进制兼容；2 + 2 + 2 = 6 | 深入完成 | 仅报告：2023 确版兼容与 API 边界，无实测和同日二进制凭据，不把旧接口当现行契约 |
| [MARG-CTRL v1](https://arxiv.org/abs/2308.12553v1) | 2023-08-25 | 即使稳定特征单独决定标签，线性 ERM 的最大间隔仍可能选捷径；改变间隔目标是数据重平衡之外的受限选择；3 + 1 + 2 = 6 | 标准完成 | 仅报告：理论条件具名，实证限最弱组分类，不把 margin 目标当跨任务抗偏差保证 |
| [FM+V-IP v1](https://arxiv.org/abs/2308.12562v1) | 2023-08-25 | 把昂贵的密集概念真值标注改为生成候选和图文相似度，再自适应选少量查询，暴露代理问答的误读；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像分类解释接口的实验例，不把概念相似度当真值、因果解释或算量上界 |
| [Single-shot Bayesian Approximation v1](https://arxiv.org/abs/2308.12785v1) | 2023-08-25 | 相对 2020 全连接回归稿新增 CNN/分类传播与单网、集成及 MC 对照，量化可换的采样预算而非重报一遍前向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 dropout 网络上的近似和 OOD 指标，不当作 LLM 不确定度或可靠度担保 |
| [Dr. DRL v1](https://arxiv.org/abs/2308.12445v1) | 2023-08-25 | 在环境漂移后按活动度部分重置、不同速度重训，拆开恢复的 episode 和时间成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型策略网、已知模拟漂移与奖励恢复的局部对照，不以低活性认定可删能力 |

## 4. 证据与知识整合

### [POLCA v1](https://arxiv.org/abs/2308.12908v1)

原榜 #260。[v1 §§2.3、3.2、5–6](https://arxiv.org/html/2308.12908v1#S5)区分推理跨 endpoint 错开的 prefill 峰值与同步训练峰值；单机反应式功率上限可能放过瞬时峰，GPU SM 限频较可控但也可能拖慢正常负载。Alg. 1 以行级遥测分级先限制低优先级，视需要再动高优先级，恢复用缓冲避免反复切换，硬保护仍由 BMC 执行。§6 实验用六周生产功率拟合出 BLOOM-176B on DGX-A100 的多优先级合成请求，一周调参、五周回放；额外约 30% 服务器容量是模拟条件下并验延迟与保护的结果，不是现场扩容。Fig. 15 改低优先级占比后高优先级 P99 可越线；单阈值 Fig. 17 也不等效，不能按平均功耗加机器。

Books 已整合：[Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#power-budget-是分层资源契约)保留同一 PDU 下的一行机架聚合功率、承载可降载低优负载的服务器占比，以及两类尾延迟和硬保护各自验收。独立写后核对了这两个分母，不采用特定扩容量作为生产结论。

### [VIGC v1](https://arxiv.org/abs/2308.12714v1)

原榜 #178。[v1 Methods、Fig. 2、Table 1](https://arxiv.org/html/2308.12714v1#S3)：VIG 和 VIC 共享参数，VIG 以指令生成问答，VIC 使用问题及已接受前句反复刷新对原图特征的读取，逐句扩展，而不是另找独立 checker。LLaVA-7B 的 36K 描述样本下，VIG→VIC 的总体分 81.4→85.8；36K 对话组总体 83.3→84.0，复杂推理却 92.6→90.9。表 1 有等数据量替换，但没有配平生成算力，也未提供独立逐条图像事实真值；LLaVA-Eval 为 30 图、90 问和 GPT-4 比较。不能由下游分数证明消除幻觉；保留 Ch29 的视觉依赖和正确性独立验收。

### [Qwen-7B C-Eval #242 评价确版](https://github.com/QwenLM/Qwen/pull/242#event-10193914858)

主线合入 `96d10eb`，UTC 08-25 14:47:57；[确版内容 `4864f7b`](https://github.com/QwenLM/Qwen/commit/4864f7b27849398c975be8ea06024f0e313fc7f4.patch)修改 `evaluate_chat_ceval.py::extract_choice`：接受某些带括号或冒号的首标签，改变正/否定表达正则，失败时仍有原 fallback。base C-Eval 仍从 A–D 标签的末位 logits 比较，不能用 chat parser 变化替代该路径。补丁也在文档新增 CMMLU 命令，不等同于一个已出版的新分数。只有冻结同批原始 chat 响应与测试集、分别跑旧新 scorer，才能归因分数差；未重打分，故不认幅度和排名。

### [FedDAT v1](https://arxiv.org/abs/2308.12305v1)

[§§3.5/4.1–4.2、Alg.1/Figs.2–3/Table 2](https://arxiv.org/html/2308.12305v1#S3.SS5)：每轮开始把共享 adapter 复制冻结，连同私有 adapter 做双分支 teacher，与可更新的共享 adapter 双向蒸馏；本地 teacher 不上传。ALBEF 五域 VQA 切片，FedDAT 与联邦 Adapter 都上传 2.86M 参数，三 seed 均值 64.36 对 59.81，但全参联邦 66.46；这是固定上传参数规模的对照，不是相同本地成本。回合通信、私有驻留、两分支前向和互蒸馏都要计；闭集答题不等真实开放问答，少传参数不构成隐私保证。

### [Selective Parameter Finetuning v1](https://arxiv.org/abs/2308.12462v1)

[PDF §§3/4、Tables 1–6](https://arxiv.org/pdf/2308.12462v1)：用重要性筛 CLIP MLP 的参数，并配 replay；冻结其余部分不等旧能力不掉。六个连续视觉数据集、五 seeds；等更新量的层定位消融中，第一层比第二层的新任务增益和预训练 holdout 较好，但后者的序列遗忘率更低（4.40 对 4.90）。T3 选择率从 .10 提到 .50，平均准确率增益 20.75→21.46、遗忘 4.90→7.79；随机更新的预训练 holdout 下降更少但学习较弱（T6）。不以约 3% 可更新参数推训练 FLOPs 下降或通用免遗忘。

### [CALM v1](https://arxiv.org/abs/2308.12539v1)

[PDF Dataset、Evaluation 和附录](https://arxiv.org/pdf/2308.12539v1)：16 个数据集抽 224 底层模板做 QA、情感和 NLI，以替换名字构造群体切片，分差是最大/最小准确率差，不把 78,400 派生实例当独立模板。固定 5-shot；作者对五个模型合并模板改写后最大相对变化不到 10%，但 OPT-6.7B 仍从 10.1→10.8，且与其他 benchmark 的大幅变化来自不同研究协议。采用的是测模板扰动，不能用低方差证明群体代表性、跨语言公平或模型规模因果。

### [Retriever–LLM Integration v1](https://arxiv.org/abs/2308.12574v1)

[PDF §§3–4、Figs.1–3、Table 1](https://arxiv.org/pdf/2308.12574v1)：NQ/TriviaQA/SQuAD 过滤 DEV、gpt-3.5-turbo-16k、温度 0，分别跑普通检索和必要时插入 gold 的 oracle。NQ gold/top-5 下串接有 19.9% 弃答；逐段问再投票降到 7.4%，但候选池已经有正确答案时，5→50 段的错投比例从 12% 增到 22%（Fig.1，不是全体错误率）。只在串接明确 unknown 时逐段回退，NQ gold EM 38.1→42.9；过滤/总结提示与先逐段再串接是另三条分支，SQuAD gold 上后者的 EM 63.9 高于 fallback 的 60.6。Fig.3 只比 top-5 token，用量不等端到端尾延迟；不能靠提示回退修复自信但答错。

### [SayCanPay v1](https://arxiv.org/abs/2308.12682v1)

[§§5–7、Tables 3–5](https://arxiv.org/html/2308.12682v1#S5)：Say 提出动作，Can 估能不能做，Pay 估目标剩余收益，后二者用域内轨迹训练；按动作而非 token 维护 beam。Vicuna 的 Ravens 汉诺塔在同 beam 策略下从 SayCan 68 到 SayCanPay 70，但 Flan-T5 的 BabyAI pickup 从 36 降到 30，Vicuna 汉诺塔的测试 cost-effectiveness 在 greedy+Pay 58、beam+Pay 52。仿真动作目录和域内估计器是成本，成功率不等环境代价、延迟或可执行性证明，也不把 beam 更宽签成单调改进。

### [Instruction Data Generation Without Closed-Source Models v1](https://arxiv.org/abs/2308.12711v1)

[PDF §§2–4、Tables 3–5、Figs.3–4](https://arxiv.org/pdf/2308.12711v1)：用开放生成器从给定结果反推指令，再用指令回读目标的置信排序过滤；另一改动是从原无监督段落先抽片段，再生成指令，改变长度分布而不是仅做清洗。固定 13,500 条 SUPERNI 训练制数、同等成品样本量，过滤使学生 SUPERNI/LongForm 40.34/9.50→45.00/9.77；把成品增到 73,256，过滤组退到 41.69/9.06。Fig.3 抽取对照支持特定 SUPERNI 设置，不能将收益全归于抽取模型、忽略生成/排序成本或迁移到其他学生；GPT-4 用作后续评价，不声称全流程没有闭源依赖。

### [Qwen-VL v1 技术报告](https://arxiv.org/abs/2308.12966v1)

New #288。08-22 的 [VL 卡](https://huggingface.co/Qwen/Qwen-VL/blob/492f41828af190731e23651b7e29337dabbdd39a/README.md)与 [VL-Chat 卡](https://huggingface.co/Qwen/Qwen-VL-Chat/blob/7ce5bb5dbf49224b5e4360d86f4ab30e15f426de/README.md)已经公开 448 推理分辨率、约 1.5B 图文训练描述、Qwen-7B/ViT-bigG 和单层 cross-attention；同期制品有 2D 位置及压缩实现。[v1 §§3.1–3.3、附录 A/C](https://arxiv.org/html/2308.12966v1)的新增是先 224 冻结 LLM 训练视觉与 adapter，约 1.4B 清洗集和约 1.5B 实际样本不能混计；再到 448 解冻全模、并入 7 类任务及交错 packing；最后视觉冻结、SFT 训练 LLM/adapter，只监督回答及特殊 token。T10 的 ViT 序列 256→1024，learnable queries 仍 256，压缩后长度不变不等视觉计算不变。OCR 的 PDF/HTML 与合成文本来源在 §3.2/附录 A；没有同预算单因子消融，不把任一任务收益签给分辨率。08-25 的制品变化另分 raw base、chat 采样和 tokenizer 修复，未见当窗新 checkpoint，见来源记录。

### [AQuant v3](https://arxiv.org/abs/2208.11945v3)

Replacement #359；[v2 PDF](https://arxiv.org/pdf/2208.11945v2) 已有校准激活舍入边界、输出误差优化、卷积融合和 BERT/GLUE 对照，表头 W4A4 与正文 W4A6 冲突。[v3 §§4–5/Tables 1–2/Figs.3–5](https://arxiv.org/html/2208.11945v3)把 T2 改为 W4A6（数值同 v2，如 MNLI 65.77→68.57，FP 84.06），不作为 W4A4 的收益；部分层的舍入判断还不如最近舍入。边界精度、模型体积口径也改写；V100 batch 32 ResNet-18 融合卷积计时非实际低位推理，文中 W12A12/W3A3 延迟比例是外推，不是端到端实测。不重报 AQuant 首发，也不外推 LLM。

### [DoReMi v2](https://arxiv.org/abs/2307.00329v2)

Replacement #450；[v1 §§4.2/附录](https://arxiv.org/pdf/2307.00329v1)已有自然语言约束集、VQA 周期检测和触发重规划。[v2 §§4.2–4.3、Alg.1/T1、附录 D](https://arxiv.org/pdf/2307.00329v2#page=5)把依历史添加/弹出约束明确交给 LLM，和用画面检验约束分权；约束生成错误不能靠检测精度消除。v2 表 3 的模拟障碍场景，密度 .6 时比较为 40/40/90，密度零三者都是 100；失败计入 90s，5 seeds 每 seed 12 episodes。该结果对比的是整条重规划策略，不是新旧约束生成的隔离消融；不外推实机可靠性或安全互锁。

### [llama.cpp 当窗合入](https://github.com/ggml-org/llama.cpp/pull/1087)

官方 PR `merged_at` 锁定源码事件，非预编译包日期。#1087 确版引入构建选项、HIP 编译和 hipBLAS/rocBLAS 路线，复用 `ggml-cuda.cu`，不能据此承诺任何 AMD 卡或性能。#2760 加 NeoX mode 2 的 CUDA kernel/dispatch，未收掉 Falcon KV offload 的另案；#2772 只消费 HF 的 linear RoPE scale，#2773 把 `rope_theta` 带到导出基频，两者不是 CUDA kernel 变化或通用长上下文保证。#2267 提供 beam API、例程及 server 分支，回调暴露可提交的共同前缀而非持有逐 beam 的稳定全量 KV；成立条件取决于 `n_past`、beam 数和调用者状态，不能比较当代吞吐或声明原版跨设备复现。各确版链接和二进制重开条件见来源记录。

### [MARG-CTRL v1](https://arxiv.org/abs/2308.12553v1)

[PDF §§2–4、Thm.1/2、T1](https://arxiv.org/pdf/2308.12553v1)：在线性构造中，标签由无噪声稳定特征决定；捷径特征尺度较大、反向少数组较小且噪声维数满足条件，最大间隔仍可能偏向捷径，非过参数化也有该反例。均匀间隔结论只在其 `d<n` 的数据生成模型和均匀间隔解成立；实际 MARG-CTRL 让损失在目标 margin 后回升。带组标注验证选参设置下，Waterbirds 最弱组 ERM 70.8、SD 80.5；CivilComments 的 marg-log 68.4，弱于 JTT 69.9，且是两 seed 均值。另一个不提供组标注的验证设置并不等于测试不需要组标签。未证明任意噪声、开放生成或训练分布的抗捷径性。

### [FM+V-IP v1](https://arxiv.org/abs/2308.12562v1)

[§§3–4、附录 A](https://arxiv.org/html/2308.12562v1)：GPT-3 生成概念，CLIP 图文点积充当回答，V-IP 用已问历史选择下一查询，以条件信息增益为理想判据。完全重复或常量查询在理想条件下无新增信息，不证明近义、噪声概念或训练成本可忽略；论文实际在训练中为样本计算候选答案。附录 A.2 的 CIFAR-10/ImageNet/Places365 可用较少查询接近全问基线，CUB-200/CIFAR-100 增问仍未追平；A.1 单个样本通过在查询链中改正错误概念分数翻回正确类别，说明代理错读能影响判决，不是验证所有解释都忠实或实际总成本下降。

### [Single-shot Bayesian Approximation v1](https://arxiv.org/abs/2308.12785v1)

[旧 2020 稿](https://arxiv.org/abs/2007.03293v1)已经把 FC dropout 的均值/方差传播替代多次前向；[本窗 v1 §§2–4/Figs.5–7](https://arxiv.org/html/2308.12785v1)新增了卷积、池化/softmax 的近似与留出五类的 CIFAR-10 OOD 对照。以预测熵做区分，作者 20 次重复中约 20 次 MC 前向的 AUC 接近 MP，约 30 次略超过 MP；5 个模型的集成另付训练和多次推理开销。表示的是给定近似、dropout 训练与类别划分的估计取舍，不是后验相等、校准证明或 LLM 工作负载加速结论。

### [Dr. DRL v1](https://arxiv.org/abs/2308.12445v1)

[§§IV-B、V–VI、Table I/Fig.4](https://arxiv.org/html/2308.12445v1)：在旧环境的轨迹上用神经元激活量作代理，对部分低活跃单元缩放重初始化，再整体微调，而非对“技能”做直接删除。三类训练算法和三个 Gym 环境，在同训练上限比较漂移后的奖励恢复，成功门槛是与旧环境相同的 100 连续 episode 平均奖励。Table I 的 PPO CartPole 达标 episode 降 45.9%，但达到阈值的时间反增 20.5%，作者指向单 episode 更多步；不能只看达标 episode，也不能由低激活断定长期或稀有能力可丢。无真实生产漂移的验证。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 各缺档机构以带日的同窗目录或具名作者正文重开相应来源；stat.ML 等同期原榜或带版本的修订公告。#436 PromptBench 只在收到独立可核的防御对照和评估条件时重开，不需要攻击方法或复现。llama.cpp 仅凭同期二进制发行的标签、时戳、提交和资产清单重开产物层，不重复源码检查。[来源记录](../_sources/daily-20230826/DISCOVERY.md#作者续查当窗处置)的缺件不用于正面证据、不进入 Books、不支持无遗漏断言。混元按授权暂停。

## 6. 复核

复核者：Archimedes（原稿与新增 17 项、来源及 Ch63 实际写后），Codex（正文更正和终稿同步）；不复签各自证据。

结论：通过

- POLCA 按同一 PDU 的行级功率、服务器占比与高低优 SLO 的实际证据签书稿，不把轨迹回放当现场扩容。VIGC 核逐句刷新及表 1 反侧；FedDAT 纠正为一个双 adapter 教师；DoReMi 的旧 Alg.1 不再列为 v2 增量。Qwen-VL 两次发布与代码分账，AQuant v3 只签 W4A4→W4A6 的表头修正。
- 核原榜三栏及 stat.ML 交集 12，补 Dr. DRL 直接榜位；只采用 Code Llama 的正确早稿先后，按版本正文抽核 SeamlessM4T、Halo 与 CLIPN，按早稿排 Geodesic；同日主线改动不认作二进制已发。缺档不签覆盖。V3 结构校验通过。
