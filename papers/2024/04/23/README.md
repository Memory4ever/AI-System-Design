# Daily Research — 2024-04-23

**规范：** V3
**窗口：** 2024-04-22 ～ 2024-04-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:24:24+08:00

## 1. 结论

本窗两个需要改书的区别：RAGCache 在同一次检索尚未结束时投机计算，只有最后有序文档与草稿条件一致才交付；NFDM 把前向噪声路径也纳入训练，却仍保持可直接抽中间状态的接口。分别补 Ch76 和 Ch24。Groma 的区域定位与语言读出分责已由 Ch23 承载。两项重要评价提醒：在小验证集反复择优就得用相同选择预算的零基线，读到更多临时证据也仍须检查提示、真实任务和评委允许什么。

本窗验收 45 个唯一材料家族（40 个首发、5 个实质修订），完成 13 项深入、32 项标准证据审阅。Books 两项整合、一项已有覆盖，其余仅报告。没有运行论文实现或复现。arXiv 宽板 560 行只作发现和查漏，不作筛过的学术摘要数。机构历史缺口与窗外发布在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 相邻项和 [Research](https://openai.com/research/) 定点 04-20～04-23；[Instruction Hierarchy](https://openai.com/index/the-instruction-hierarchy/) 的作者页与精确 arXiv 原板分开 | 已检查 | 作者公告折 04-20 BJT，后发 arXiv 04-23；04-23 enterprise/child-safety 亦窗外 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 及 [Alignment News](https://www.anthropic.com/news?subjects=alignment)，按 04-22、Claude/解释性查邻近 04-02、04-23 和 [Circuits Updates 04-26](https://www.anthropic.com/research/circuits-updates-april-2024) | 受阻 | 未取得目标日完整 Research 历史切片，不将相邻知名文章移日 |
| SRC-GOOGLE-AI | [Google April Research Blog](https://research.google/blog/2024/04/) 目标月段；[DeepMind Blog](https://deepmind.google/blog/page/9/) 相邻春季档和 04-19 Ethics；对 04-22 模型/系统发布作官网定点 | 已检查 | Research 04-19 Gboard、04-23 broken builds 均在窗外 |
| SRC-META-AI | [Meta AI Blog p8](https://ai.meta.com/blog/?page=8) 04-18 Llama 3 与后续相邻条目，[FAIR](https://ai.meta.com/research/) 定点模型训练/分布式性能作者 | 已检查 | 原板论文按 arXiv 归一，未另见目标日独立 Meta 公告 |
| SRC-QWEN | [Qwen Blog p8](https://qwenlm.github.io/blog/page/8/) 从 [CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/) 04-16 到 [Qwen1.5-110B](https://qwenlm.github.io/blog/qwen1.5-110b/) 04-25 的相邻段 | 已检查 | 目标窗作者博客未命中 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)、[API 日志](https://api-docs.deepseek.com/updates/) 按 04-22 模型/推理点查 | 受阻 | VL/V2 邻档只支持 03 月及 05 月事件，04-22 原档未恢复 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 从可见最早 05-29，和 [MoonshotAI](https://github.com/MoonshotAI) 组织按长上下文/Agent 的定点 | 受阻 | 04-22 目录/正文未恢复 |
| SRC-TENCENT-HUNYUAN | 维持暂停，没有查询等效来源 | 不适用 | 授权范围外 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4 项目记录](https://github.com/zai-org/GLM-4#project-updates)、[官方日志](https://docs.z.ai/release-notes/new-released) 的历史锚与目标日定点 | 受阻 | 缺可复查 04-22 Research 历史切片 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Research/Blog](https://seed.bytedance.com/en/research) 论文/博客类型 offset 0、20、40；点查 decoupleQ、MoMA 官方 artifact、Hyper-SD 精确历史 | 受阻 | 实到 47/52、2/31，原窗口无法做零命中结论；decoupleQ 在 arXiv 保一族；[MoMA checkpoint 官宣](https://github.com/bytedance/MoMA#release) 无机制增量 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 按模型训练/部署和 04-22 定点 | 受阻 | 现行目录不能代表旧当日发布 |
| SRC-XIAOMI-MIMO | [初代官方 repo](https://github.com/XiaomiMiMo/MiMo) 及 [2025 首代 v1](https://arxiv.org/abs/2505.07608v1) | 不适用 | 家族在 2025 才公开 |
| SRC-MINIMAX | [英文/中文官方技术入口](https://www.minimax.io/blog)、[Agent Blog](https://agent.minimax.io/docs/techblog)、[abab6.5 具名公告](https://www.minimax.io/news/abab65-series) 定点 | 受阻 | 只据原件确认 04-17 所指事件，不覆盖 04-22 |
| SRC-ARXIV | [4 月 22 日原始 CS 公告](https://web.archive.org/web/20240423004749id_/https://arxiv.org/list/cs/new) 至 New/Cross/Replacements 三组尾；[主题、精确版、去重](../_sources/daily-20240423/DISCOVERY.md) | 已检查 | 宽板 313/29/218，不是论文全域召回；NFDM 的 Cross 另有 DOI 联合时间限定 |
| 表外：[Microsoft](https://www.microsoft.com/en-us/research/publication/phi-3-technical-report-a-highly-capable-language-model-locally-on-your-phone/) | 只核 Phi-3 [Azure 原公告](https://azure.microsoft.com/en-us/blog/introducing-phi-3-redefining-whats-possible-with-slms/) 与 [作者仓 HF commit](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/commit/65be4e00a56c16d036e9cbe96b0b35f8aa0f84b0) | 已检查 | 04-23 产品公告；可见 payload 的 UTC 提交折 BJT 04-23，不算 04-22 |
| 表外：[Apple OpenELM](https://machinelearning.apple.com/research/openelm) | 只核 [精确 v1](https://arxiv.org/abs/2404.14619v1)、[初版仓历史](https://huggingface.co/apple/OpenELM/commits/main) 与 04-24 原板 | 已检查 | 官方页仅月份；论文首个可证公告 04-24，早期仓记录不支持本窗 |
| 补检：[DataCite](https://api.datacite.org/) | 对 NFDM exact DOI 的 arXiv 登记和官方日程交叉核验；必要的作者项目/精确版本点查见发现记录 | 已检查 | 登记是联合推断的上界，非论文实际公开时刻 |

没有新触发的按需来源或每周扫描；未使用 Catchup，暂停来源未恢复。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RAGCache](https://arxiv.org/html/2404.12457v1) | 2024-04-22 | 同一次检索的中间 top-k 可先算，但最终有序文档一致才允许交付；同文档不等同一 KV 前缀；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 Retrieval 提前执行](../../../../books/part-07-agent/76-rag.md#retrieval-可以预测未来需求但必须允许取消与过期) |
| [Neural Flow Diffusion Models](https://arxiv.org/html/2404.12940v1) | 2024-04-22 | 把前向条件路径也纳入可学习建模，同时保留直接抽任意时刻状态的训练接口；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 前向路径](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干) |
| [Stronger Random Baselines for In-Context Learning](https://arxiv.org/html/2404.13020v1) | 2024-04-22 | 多次用同一小验证集择优时，随机参考也按相同试验数取最大，隔离挑选带来的膨胀；3 + 1 + 3 = 7 | 深入完成 | 仅报告：Ch66 保独立 holdout 与配置搜索边界，随机基线公式只在本协议有效 |
| [Diff-Control](https://arxiv.org/html/2404.12539v1) | 2024-04-22 | 让上一动作窗口作为下一轮去噪的软条件，与当前观察并入，不把上一次提案原样执行；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch26 已把前一状态、执行前缀和实时观察分责，实机证据窄 |
| [decoupleQ](https://arxiv.org/html/2404.12759v1) | 2024-04-22 | 保留可部署的共享整数码与浮点 scale/offset 表示，却把参数的求解从格式约束中解开；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch49 已分离校准与实际 kernel，论文未验证新执行合同 |
| [mOthello](https://arxiv.org/html/2404.12444v1) | 2024-04-22 | 统一输出空间是跨语迁移的额外条件，probe 可迁移不表示生成输出也能迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成语言与可观测棋盘状态的诊断 |
| [AmbigDocs](https://arxiv.org/html/2404.12447v1) | 2024-04-22 | 把同名但不同实体的事实串线单独诊断，不用单文档准确率掩盖多证据混淆；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 Wikipedia disambiguation 与自动评分 |
| [Characterizing LLM Abstention with Context Perturbations](https://arxiv.org/html/2404.12452v1) | 2024-04-22 | 同题删证据、换无关证据、补上下文会改变拒答与正确率关系，二者须分测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：QA 拒答对照而非科学或临床事实 |
| [NormAd](https://arxiv.org/html/2404.12464v1) | 2024-04-22 | 给国家、社会价值或明确规则的条件不同，显式规则下仍要分文化与同意标签切片；2 + 1 + 2 = 5 | 标准完成 | 仅报告：社会规范情景是评价设置，不是文化真理 |
| [FedCola](https://arxiv.org/html/2404.12467v1) | 2024-04-22 | 单模态客户临时借跨模态子块，再折叠可线性部分并按层分配聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联邦原型不是隐私、安全或多机构部署证明 |
| [BIRD](https://arxiv.org/html/2404.12494v1) | 2024-04-22 | 用假设分支与 entailment 计算器替代纯 verbalized confidence，但评估只测有限偏好排序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：概率排序不等校准真值 |
| [Adaptive Memory Replay for Continual Learning](https://arxiv.org/html/2404.12526v1) | 2024-04-22 | 容量充足但每步预算固定时，按当前任务选择 replay 的价值不同于有限记忆 coreset；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保训练预算/样本访问条件 |
| [Lean Copilot 扩展稿](https://arxiv.org/html/2404.12534v1) | 2024-04-22 | 重要修订：同核心早稿后新增前提检索接口与 proof-step 聚合读数；不重复评分 | 深入完成 | 仅报告：旧定理对照并非新增证明能力 |
| [GenVideo](https://arxiv.org/html/2404.12541v1) | 2024-04-22 | 从源和目标 latent 估计形变范围，用噪声对应校正跨帧一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有目标参考的局部视频编辑 |
| [XMAdapter](https://arxiv.org/html/2404.12588v1) | 2024-04-22 | 双模态 cache 保留不同相似证据，并用差异选择难样例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP 少样本分类 |
| [End-to-End Verifiable Decentralized Federated Learning](https://arxiv.org/html/2404.12623v1) | 2024-04-22 | 把验证边界从梯度和聚合延伸到受认可设备的数据来源，但无法赋予样本语义真值；2 + 2 + 2 = 6 | 深入完成 | 仅报告：证据链防御约束，非私有数据真实性的一般结论 |
| [Discoverable Visual Concepts in Pre-trained VLMs](https://arxiv.org/html/2404.12652v1) | 2024-04-22 | 将物种名或类别捷径从概念提示去掉，再测通用属性是否与可观察特征一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限概念评测，不推模型内部唯一表示 |
| [Universal Multi-GPU Training Performance Modeling](https://arxiv.org/html/2404.12674v1) | 2024-04-22 | 用 execution trace 的跨 rank / 内 stream 依赖、数据分布与 collective 拓扑共同预测完整 step；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预测误差和配置选择与实测生产验收分开 |
| [SOPHON](https://arxiv.org/html/2404.12699v1) | 2024-04-22 | 在保留原任务的同时，定义有限适配环境下的受限域迁移阻力；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御性假设，不是可强制的使用控制 |
| [Dynamic Temperature Knowledge Distillation](https://arxiv.org/html/2404.12711v1) | 2024-04-22 | 师生各自按样例调 softening，而不共用一个温度解释难度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉分类蒸馏，不外推 LLM |
| [DeePEn](https://arxiv.org/html/2404.12715v1) | 2024-04-22 | 将异词表分布投影到共享 token 锚相对空间，反演给主模型而不是逐 token 同名相加；2 + 2 + 2 = 6 | 标准完成 | 仅报告：开放 logits 下的近似 ensemble |
| [HalluciBot](https://arxiv.org/html/2404.12535v1) | 2024-04-22 | 把部分失误风险估计前移到生成之前，分开题目压力、模型/协议固定与答后核验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预警不是事实裁决 |
| [Show and Grasp](https://arxiv.org/html/2404.12717v1) | 2024-04-22 | 先用基础模型枚举 mask，让少量目标示例只给组内候选定身份，再交独立抓取生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限受测抓取场景与可见支持 |
| [PDF-MVQA](https://arxiv.org/html/2404.12720v1) | 2024-04-22 | 多页文档空间上下文要定位实体集合，不能只测最相关段，也不把召回及精确交集混算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构检索，不作为领域研究采用 |
| [Relevant or Random?](https://arxiv.org/html/2404.12728v1) | 2024-04-22 | 控制自生成示例的内容和正确性：相关性高不一定让推理更好，须有无关但同预算对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 ICL 提示比较 |
| [TextSquare](https://arxiv.org/html/2404.12803v1) | 2024-04-22 | 把 OCR/视觉答案生成、推理增广和多上下文一致过滤分开，检查各类监督的贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉文本合成与教师绑定 |
| [LoCo-LMs](https://arxiv.org/html/2404.12843v1) | 2024-04-22 | 把给定逻辑规则施加到训练中的概率约束，不把外部规则求解器绑定到所有推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 BeliefBank/Macaw |
| [MSIER](https://arxiv.org/html/2404.12866v1) | 2024-04-22 | 多模态 in-context 检索应区分 query 与示例可见模态，并用任务完成效果监督选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三个任务的受控检索，不外推教师分数 |
| [LLM-R2](https://arxiv.org/html/2404.12872v1) | 2024-04-22 | LLM 提议规则而 DBMS 重写器执行，分别测规则有效性、实际查询时延和改写开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据库规则和成本范围限定 |
| [Statement-Tuning](https://arxiv.org/html/2404.12897v1) | 2024-04-22 | 用共享真假判分器替代固定任务分类头，允许以新自然语言 statement 提供有限候选标签；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可枚举分类任务，不是通用生成系统 |
| [TF-GPH](https://arxiv.org/html/2404.12900v1) | 2024-04-22 | 允许同批不同图片间 attention 消费外观条件，比较相似重权而不重训 diffusion；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定绘画合成的局部适用性 |
| [Purposer](https://arxiv.org/html/2404.12942v1) | 2024-04-22 | 把已知未来目标条件与尚未生成的动作分流，使自回归动作序列能消费场景和约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线人体动画，不等实时机器人控制 |
| [In-Context Latent Knowledge Estimation](https://arxiv.org/html/2404.12957v1) | 2024-04-22 | 用关系内示例协议对比 prompt 单点，显示从参数读到多少事实依赖测试接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 T-REx-MC/Wikidata 候选和可读出性 |
| [CFMM — Eyes Can Deceive](https://arxiv.org/html/2404.12966v1) | 2024-04-22 | 同图配真实与反事实问题，区分看到真实图像与正确执行假设条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限反事实 QA，不是物理干预证明 |
| [Effects of User Feedback on Dialogue Evaluation](https://arxiv.org/html/2404.12994v1) | 2024-04-22 | 判分时是否给出下一用户轮次改变可判断的用处与评分一致，须声明此信息何时可见；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评价有 hindsight 的条件差异 |
| [Groma](https://arxiv.org/html/2404.13013v1) | 2024-04-22 | 把可指代区域编码为局部视觉 tokens，输入和文本输出共同以同一 region handle 关联空间；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 区域地址监督](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从长描述覆盖到区域地址监督) |
| [Sample Design Engineering](https://arxiv.org/html/2404.13033v1) | 2024-04-22 | 分别改变 SFT 输入是否进 loss、输出结构和 rationale 顺序，避免照搬 prompt 工程最佳设置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：下游任务和格式解析协议窄 |
| [Uni3DR²-LLM](https://arxiv.org/html/2404.13044v1) | 2024-04-22 | 同一可学习三维表示同时供体素重建和问答使用，减少把零散二维投影误当三维关系；2 + 2 + 2 = 6 | 标准完成 | 仅报告：扫描/提问条件下的空间表示 |
| [MoVA](https://arxiv.org/html/2404.13046v1) | 2024-04-22 | 先按题和图选择视觉专家，再在选中支路内部软融合，区别路由和表示消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：外部视觉专家与受限训法，不是模型内 MoE 系统结果 |
| [MASE — A Dataflow Compiler v2](https://arxiv.org/html/2307.15517v2) | 2024-04-22 | 重要修订：把原通用 MASE IR 论证重定为 MX 格式、资源约束与数据流映射的具体对照；不重复评分 | 深入完成 | 仅报告：FPGA 实测与综合/搜索边界 |
| [When Large Language Models contradict humans? v2](https://arxiv.org/html/2311.09410v2) | 2024-04-22 | 重要修订：扩模型族，加入提示诱导强度的反例，削弱单一规模/训练归因；不重复评分 | 深入完成 | 仅报告：行为诊断而非 RLHF 因果 |
| [Cost-Performance Optimization for Low-Resource Language Tasks v2](https://arxiv.org/pdf/2403.05434v2) | 2024-04-22 | 重要修订：费用比比较从分类扩展到生成；翻译、转写与任务质量的方向可分离；不重复评分 | 深入完成 | 仅报告：当时服务计费和任务子集 |
| [MM1 v4](https://arxiv.org/pdf/2403.09611v4) | 2024-04-22 | 重要修订：更正预训练 token 预算及数据混合图中的一个报告值；不重复评分 | 深入完成 | 仅报告：改正版本事实，不倒改首发或实验结论 |
| [CORI](https://arxiv.org/pdf/2404.12618v1) | 2024-04-22 | 正字法预切分、来源语和罗马音对齐分别决定跨文字迁移，不默认英语提案最佳；2 + 1 + 2 = 5 | 标准完成 | 仅报告：中日韩越受限 NLU 迁移 |
| [CaBaFL](https://arxiv.org/html/2404.12850v1) | 2024-04-22 | 让慢设备更新合格后进第二层聚合，同时用特征分布选择配套参与者，分别处理时延和数据偏斜；2 + 2 + 2 = 6 | 标准完成 | 仅报告：100 客户模拟中重算训练/网络各自费用 |

## 4. 证据与知识整合

证据按每条链接的精确版本判读。没有披露的精度、请求分布、并发、部署 SLO 记为 Not Disclosed 或不适用；作者的研究对照不替生产复验。

### [RAGCache](https://arxiv.org/html/2404.12457v1)

§5.1 Fig.8–9/Alg.1 把已确定顺序的文档依赖组织成 knowledge tree；同一 D3 接在 D1 或 D2 后不是同一 KV，保连续前缀并按重算成本、大小、频次与时间作层级替换。§5.2 重排要有等待上限。§5.3 同一 query 读阶段 top-k，候选变化则取消旧分支；只有最后有序材料不变才可返回预先生成的结果，错误分支不取得 evidence 权；空闲最优推导限 G/G/1、batch 1、即时取消与阶段假设。§6–7 vLLM/Faiss 原型在 Llama2/Mistral 与 MMLU/Natural Questions，及双 H800 更大模型 case，对照 baseline 的 TTFT、吞吐和 ablation；请求率、locality、显存和数据集影响结果，不能给任意并发尾时延或回答准确性签字。Ch76 已补这种 exact-query 提前执行，和 PipeRAG 滞后 query 与 TeleRAG 只搬候选簇各有边界；Ch45 不另复制。

### [Neural Flow Diffusion Models](https://arxiv.org/html/2404.12940v1)

§3.1–3.5 Eq.9–18、App.A.1：条件于 clean x 和时间 t 的噪声可逆映射直接构造 z_t；条件 score/反向场依赖可微性、反变换与密度资格。训练联合优化前向变换和反向预测、端点 prior/reconstruction，采样并没有 clean x，靠预测后再求解。§4、§5/T1–2 区分 likelihood 与 NFDM-OT 少 NFE 的 Euler 图像对照；实测仍是条件 Gaussian 参数化，较直路径不是所有分布的正当性或同墙钟质量，§7 训练 iteration 约 2.2 倍并限制外推。Ch24 保留固定路径及独立 sampler 优化，补条件路径可学习；不称复杂非高斯已实证。

### [Stronger Random Baselines for In-Context Learning](https://arxiv.org/html/2404.13020v1)

§3–4/Fig.2/App.A：每个随机分类器独立猜标签的正确数服从 Binomial，最大值 CDF 是各独立 CDF 的乘积；n 小、t 大推高择优零基线，t=1 回到普通 chance。§5/Fig.3–4/T1–2 在六种 7B 四比特模型、16 个 BIG-bench Lite、最多 200 个提示候选验证；56 个超单次 baseline 的结果不再超择优 baseline，另用 held-out 分割做预测对照。这个 null 不能任意修正强相关提示/自适应搜索，不是显著性检验或放弃 holdout 的授权。

### [Diff-Control](https://arxiv.org/html/2404.12539v1)

§II-A–C / Fig.3：用 Bayesian 类比把已生成的前一窗口经 ControlNet 编码为条件，基本策略读当前视觉/语言并生成新窗口；没有形式稳定性或必须延续旧预测的硬约束。§III–IV/T2、Fig.7–8 在舀鸭和三次鼓击的报告实机试验中比较 Diffusion Policy 等、边界位置间隙与成功；两种任务/有限次数和条件，轨迹接得平不等代价下降、及时避障或真实接触安全。Ch26 短 chunk 与 controller 回退不变。

### [decoupleQ](https://arxiv.org/html/2404.12759v1)

§3.2–3.5 Eq.5–11：固定浮点分组参数优化整数，再固定整数解连续问题；可冻结码并在 block-wise recovery 中调 scale/offset 与 norm。§4/T1–3/Fig.2–4 的私有 ASR W2A16g64 WER 与 Llama 128×2048 C4 校准、WikiText2 PPL 分账。较精优化在加入恢复时不保证最优 PPL，校准规模、负担与实际缓解不可分；作者也记有 13B/7B 结果反常。未验证 kernel、服务并发或硬件吞吐，不把均匀格式等同既成加速。

### [mOthello](https://arxiv.org/html/2404.12444v1)

§3.4、§4–5 以 Othello 游戏共享底层局面但换 token 语言；跨语 probe 和迁移用不同实验支持，anchor token 有助对齐，单有对齐不足，统一输出空间是额外干预。八层小模型、人工语言同构与棋法分布控制不证明真实语言共享路径，词表/输出成本需在真实任务重测。

### [AmbigDocs](https://arxiv.org/html/2404.12447v1)

§3–4 在 Wikipedia 消歧页构造，评估分别有 gold、检索及混合文档，区分只答一义与将实体属性合并。样本人工检查仍有噪声；Llama、GPT-4（500 子样本）与 gold 供给不同，检索配比、抽样和 judge 影响结果；不是问答输出的通用身份保证。

### [Characterizing LLM Abstention with Context Perturbations](https://arxiv.org/html/2404.12452v1)

§3–5/T3–4、Fig.2 跨四种 QA 数据和模型，真假题有时表现为不拒答，部分无关上下文则提高弃权分；BioASQ 不是典型同向。选择题格式、拒答模板及 intended answer 判定会同时改变指标；不能让 abstention/accuracy 单独批准任意领域可靠性。

### [NormAd](https://arxiv.org/html/2404.12464v1)

§3–5/Fig.3–6 在 75 国来源的短故事控制条件信息，按礼物、餐饮与 yes/no/neutral 切片。英语群体等差异与文档/标注语言、样本难度、顺从倾向共变；不得把总体准确率或典型礼仪题外推为人口行为判断。

### [FedCola](https://arxiv.org/html/2404.12467v1)

§4.2–4.3/Fig.2 把冻结另一模态的部分权重经可学习 gate 注入本地线性路径，上传折叠权重，并将 attention 与 MLP 的聚合责任区分。§5 混 CIFAR/AG News 单模态与 Flickr/COCO 配对数据，比较不同混合/层配置；双下载、表征兼容、客户异质和未测试的隐私条件仍付费。

### [BIRD](https://arxiv.org/html/2404.12494v1)

§3 先生成可能解释的因子，再用模型支持度及拟合项形成条件估计；§4.2/T1、App.T5 对照直接概率、CoT、EC 及去除抽样。人类只比较两条件对结果的支持程度，F1 非频率校准；候选漏项和 entailment 误差不消失。

### [Adaptive Memory Replay for Continual Learning](https://arxiv.org/html/2404.12526v1)

§4 将全历史中的 replay 选择作 bandit 并用 Boltzmann 采样权衡去留；§5 与全存储随机回放比较视觉 MAE 与 Llama7B LoRA，部分域收益明显、其他更小。固定在线计算的口径不含无限数据管理，增加 replay 会减少新数据预算；不是任意全参数持续训练无遗忘。

### [Lean Copilot 扩展稿](https://arxiv.org/html/2404.12534v1)

[2023 MATH-AI 官方工作坊稿](https://mathai2023.github.io/papers/4.pdf) 已公开 FFI、tactic 建议与 proof search，旧 Table 1 上的 50 题自主成功和平均人工步骤与 arXiv Table 1 相同。只保本窗可定位差额：§2–3 拆开本地／外部模型、文本／向量读口，§3.3 明确把候选前提检索纳入 Lean 中的提案接口，§5 增加按题平均的已自动化步骤比例。它不是新增成功样本或对前提检索的单独因果对照。证明核仍拥有验收权，候选可能错误；代码/库适配、IDE 时延和自然语言命题的正确转写未由实验证明。

### [GenVideo](https://arxiv.org/html/2404.12541v1)

§3 InvEdit 根据源/目标形状定位编辑与孔洞范围，跨帧 noise correction 保持部分时序；§4/T1、Fig.8 在 SD-unCLIP v2.1 源视频调时序层与 DDIM 设定对照，目标图只提供给部分 baseline。背景保持/外形和时序要分别验收，源视频训练与算法迭代不免费。

### [XMAdapter](https://arxiv.org/html/2404.12588v1)

§2–3/T1–4 在 image/text cache 后调相似权和 hard sample；16-shot ImageNet 与变体、多个 CLIP backbone 的迁移，并于单 RTX3090、batch32 对照复杂度。共享类别和固定 support sets，融合权随数据改变；不支持通用跨模态 memory 或检索正确性。

### [End-to-End Verifiable Decentralized Federated Learning](https://arxiv.org/html/2404.12623v1)

§IV–VII 的两阶段证明以设备注册和被签数据作出处证据，再接更新/聚合验证；先有可信签发/测量才能成立，隐藏值不等匿名、传感值也不是独立事实。§VII/T1–3 的可行性原型使用 UCI activity 与特定电路/交易开销；新增验证要支付 prover、设备和链费用，未验证大模型训练或抗现实部署风险。

### [Discoverable Visual Concepts in Pre-trained VLMs](https://arxiv.org/html/2404.12652v1)

§3.2/Fig.1 的类别词捷径和概念非可见反例；§3.3–4 用视文两侧互信息/筛选给通用属性，对六类视觉识别数据/人评作对照。文字命名、相关属性和数据集共现仍限制因果解释；probe 与正确类别预测不等真正读出该概念。

### [Universal Multi-GPU Training Performance Modeling](https://arxiv.org/html/2404.12674v1)

§III-B–E/§IV–V：CPU 序列、rank 等待、DLRM embedding 数据分布与 collective 不单独相加，事件驱动合并；以两类平台 DLRM、GPT2 等对照 step 误差和选 sharding 的命中。DLRM 的 all-to-all 压力不等 LLM 所有并行；新通信栈、拓扑和小 op 缺 profile 需重新标定。

### [SOPHON](https://arxiv.org/html/2404.12699v1)

仅采防御口径。§III–V 以受限迁移和原域保持构成联合约束，在作者列举的分类/生成模型、有限训练方法/优化器配置比较；评价的是当前条件下的学习障碍与成本，不证明未来模型持有者的行为、不同目标或自适应替代无法发生。§VII 未建立形式保证；不复述脱离边界的技术。

### [Dynamic Temperature Knowledge Distillation](https://arxiv.org/html/2404.12711v1)

§3.2–3.3 计算 logits sharpness 代理，为每个样本分别调师生温度；§4 在 CIFAR-100/ImageNet 与固定及动态方案、target/non-target KD 对照。拉平两个分布形状不是目标标签真值，也不保证更好的生成师生迁移，训练额外温度估计有成本。

### [DeePEn](https://arxiv.org/html/2404.12715v1)

§3.2–3.4 以共有 token 嵌入相似定义相对表示，合并后迭代反演回主模型词表；共有字串不是相同切分或语义，反演非唯一。§4 指定模型组和六任务评估与子组消融，需多模型与每步搜索，对任意词表、输出 law、API 或端到端延迟未给保证。

### [HalluciBot](https://arxiv.org/html/2404.12535v1)

§4–6/T3–4 以同模型输出和题目变体造训练标签，再用 encoder 预估二元/多类分数，线上预测本身不生成答案。以 GPT-3.5-turbo、英语语料与固定 QA 模式的标签衡量，阈值和自动生成误差影响结果；造标签的生成计算并未消失，不能直接拒绝或审责真实提问。

### [Show and Grasp](https://arxiv.org/html/2404.12717v1)

§IV 的 SAM/CutLER propose，反转 query/support 角色使类别 prototype 减少背景干扰，再进入抓取路径；§V 以 GraspNet/OCID 和有限真实抓取评估一/五示例。分割 sampler 覆盖、相似度与动作选择都有失败；不是跨本体架构或实机安全证明。

### [PDF-MVQA](https://arxiv.org/html/2404.12720v1)

§5.2–7/Fig.5–6：将段表图实体与跨页布局绑定，比较 crop 和 patch 以及局部联合粒度。较远页输入会让 joint coarse/fine 的精确指标掉，召回却可能更稳；EM、partial-match、MR 不互换。论文类文档的实例顺序、噪声与医学语料来源只作用于结构阅读测试，非临床采证或通用端到端回答保证。

### [Relevant or Random?](https://arxiv.org/html/2404.12728v1)

§4/T1–3 用 GPT-3.5 温度 0，BBH 与 GSM8K/MATH，部分实验三随机抽样；BBH 平均相关优而数学上无关可更好，影响并非单一方向。好例子可能只给格式或产生更多可用计算，成本和 correctness 同时影响，不由随机示范推广无关证据。

### [TextSquare](https://arxiv.org/html/2404.12803v1)

§3.1–3.4 从闭源教师自提问、解题/解释，再用不同提示上下文的一致性筛选，§5/T1与数据消融看 OCR、文档及普通 VQA。一致不等真实 OCR 或独立评分，图像分辨率、teacher 能力、推理标签和数据量同时影响结果，不能拿 10M 数据或跨榜优胜当因果。

### [LoCo-LMs](https://arxiv.org/html/2404.12843v1)

§2–3/T1–2 用受限逻辑蕴含的 semantic loss 与事实标签训练 Macaw-Large，区分事实 F1 与自洽率，对照 SFT 与 ConCoRD。只有前件训练时标签偏斜可诱导全假口径；规则不完整、真值和稀有例独立检验，不能把一致性当开放世界正确。

### [MSIER](https://arxiv.org/html/2404.12866v1)

§3.2–3.3/Fig.2–3 比图-图、图-图文和屏蔽文字等配置，用示例产生的性能差给双路径 retriever 学习。§4 图文任务的收益与图像相似之外的内容有关，但监督需要额外推理，reader/score 改变未验，不能让文本标签泄漏为无条件优势。

### [LLM-R2](https://arxiv.org/html/2404.12872v1)

§4–6 用学习得到的 query representation 检索 demonstrations，再发规则给 Apache Calcite，而非让自由文本改写接管等价性；TPC-H/IMDB/DSB 对照，CPU 多次运行与总 rewrite 延迟各自统计。规则库/查询覆盖决定有效性，任意 SQL 功能和生产负载无保证。

### [Statement-Tuning](https://arxiv.org/html/2404.12897v1)

§3–4 用多任务多模板训练 RoBERTa 二分类输出，再对每个 candidate label 文本打分，以 Zero/Few-shot 与尺度对照。依赖扩展为有限陈述、提供候选及模板质量；每标签单独编码高标签数更贵，不等小 encoder 拥有任意生成能力。

### [TF-GPH](https://arxiv.org/html/2404.12900v1)

§4.1–4.2 把背景、前景和合成图各自编码，用 shared attention 与相似度重配送给冻结模型；§5 在作者 harmonization 评价比较修图组。相似度与输入配准会牺牲主体/局部外观，三路编码与反演仍费，不批准一般背景保持或低成本编辑。

### [Purposer](https://arxiv.org/html/2404.12942v1)

§3 用动作离散码、事先给出的路径/终姿和历史动作的双分支读口，不读取未来真动作标签作计划。§4 HUMANISE/PROX，碰撞/接触、分布和条件消融各自报告，手设路径、离线 mesh 与短段串接不证明真实接触、动作可执行或任意长稳定性。

### [In-Context Latent Knowledge Estimation](https://arxiv.org/html/2404.12957v1)

§3–4/Fig.3–4 对 OPT/Llama 等采用候选及相同关系演示，与人工/挖掘 prompt 对比，并检查 separator。估到更多答对，不等参数内存可唯一识别；示例、实体、答案空间和判定协议偏差保留，不能将其写成固定的 factual capacity。

### [CFMM — Eyes Can Deceive](https://arxiv.org/html/2404.12966v1)

§3.3–3.6、§4 的 COCO 子集在 1,200 张图配基本/反事实六类型评价，既看到有条件时退化，也存在类型和选择效应。图片不做真实反事实干预，问题标注、答型和自动判分变化不代表模型欠缺所有因果推理能力。

### [Effects of User Feedback on Dialogue Evaluation](https://arxiv.org/html/2404.12994v1)

§3.4–3.5 同一 turn 加/不加用户 follow-up，前测比较分别分配和同人先后打分，主对照有随机分配；§8 报用户反馈改变 usefulness/interestingness，LLM 和 crowdworker 的维度各不同。下一轮是事后用户证据、不是实时回复时状态；某些分组更一致也不是总体真值。

### [Groma](https://arxiv.org/html/2404.13013v1)

§3.1–3.2/Fig.3：class-agnostic proposer 加用户 boxes、多层 ROIAlign，从 DINOv2 提取 region features，再以离散 proxy token 指向而不是让 Vicuna7B 直接猜坐标。§4–5/T2–3/§5.6 实验证据只支持所测 RefCOCO/LVIS-Ground 和合成指令配置，细小对象召回仍有限。Ch23 已区分 region address、坐标/输入 provenance 与语义读出；共享区域地址不认证物体属性、提案召回或下游动作。

### [Sample Design Engineering](https://arxiv.org/html/2404.13033v1)

§3.1–4.2/Fig.4 分析 Base/Chat、多方面情感、事件抽取和 NER 的 in-/out-of-domain、任务分和格式依从；部分 CoT 或结构选择和 ICL 最好操作不一致。标签构造、token loss masking、输出 parser 与适配预算共同影响，不是通用最佳模板。

### [Uni3DR²-LLM](https://arxiv.org/html/2404.13044v1)

§3/Fig.2 冻 SAM+CLIP、多尺度 coarse-to-fine voxel 表示，重建和 QFormer/LLM 为独立消费者；§4 ScanNet/ScanQA/3DMV-VQA 与模型变体验证，指标与有 GT 点云的 baseline 条件不可互作假设。视角/姿态可用性和场景类型限制推广，问答 BLEU 不是可信几何重建或实时场景图。

### [MoVA](https://arxiv.org/html/2404.13046v1)

§3.2–3.4/Fig.2–3 使用 LM 路由适配器、专家任务描述和路由训练标签，经 MoV-Adapter 对所选特征 cross-attend，再软权加合。§4.7 的消融 比 CLIP-only、融合和路由；encoder 执行费、先看查找和训练变化不能归单一 gate，不用领域诊断/文本图表分外推额外范围。

### [MASE — A Dataflow Compiler v2](https://arxiv.org/html/2307.15517v2)

[v1](https://arxiv.org/html/2307.15517v1) 已有 HW/SW IR/混精与 HLS 协同；v2 §3–5/Fig.5–9/T4 加具体 MXInt block/精度和联合搜索相对软件-only 的对照。Alveo U250 throughput 板载，面积/功耗下游工具；不同模型用 QAT 或 PTQ、含估算目标，不能用该论证签 GPU 端到端推理或无损。

### [When Large Language Models contradict humans? v2](https://arxiv.org/html/2311.09410v2)

[v1](https://arxiv.org/html/2311.09410v1) 已有跟随提示偏差；v2 App.D–H 新见一些模型同族无规模差，部分明显错误提示不再被接受，而微小偏置更难分。属性由合成提示、任务、模型/对齐共同决定；不从群体趋势推出规模或对齐方式的充分因果。

### [Cost-Performance Optimization for Low-Resource Language Tasks v2](https://arxiv.org/pdf/2403.05434v2)

[v1 PDF](https://arxiv.org/pdf/2403.05434v1)→[v2](https://arxiv.org/pdf/2403.05434v2) 新增摘要/QA/翻译/数学等六组生成数据及不同 metric；RTPCR 将效果和 token 相对成本比较，但服务费率是历史参数，翻译成本/质量、不同语种和标签皆是 confound。不能据此给现在 API 报价或所有生产路由规则。

### [MM1 v4](https://arxiv.org/pdf/2403.09611v4)

[v3 PDF](https://arxiv.org/pdf/2403.09611v3)→[v4](https://arxiv.org/pdf/2403.09611v4) Fig.5 一值 58.7→53.6；§4 同 200k step 改约 100B→400B token，仍列 4096 length、512 sequences、解冻、图像上限和框架。两个数来自不同部分，不把修前和修后合并作独立 training run 或新增缩放律；架构和适用边界不动。

### [CORI](https://arxiv.org/pdf/2404.12618v1)

[精确 PDF](https://arxiv.org/pdf/2404.12618v1) §6–8/T5–6 的 XLM-R 同设定基线里，预切分本身给显著变化；罗马音单独用反而差，联合对比目标优于朴素融合的部分结果。拼音近不等词义一致，数据集、文字系统、分词与目标语言不能外推到通用 LLM。

### [CaBaFL](https://arxiv.org/html/2404.12850v1)

§4–5 低层积累同版本设备更新，高层收已满足条件的中间模型，feature balance 选择异构数据支集；CIFAR/FEMNIST、三小分类网络和 100 设备模拟的异构设置。额外训练轮数与周期性特征上报参与结果，不可归单一 aggregator；不是 LLM/GPU 集群训练速度或隐私保证。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- [Anthropic](https://www.anthropic.com/research)、[DeepSeek](https://www.deepseek.com/)：邻接官方技术页不覆盖历史目标日；只在取得各自 04-22 档案或有公开日期与技术正文的同窗原发后重开对应行。
- [Kimi](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/) 和 [MiniMax](https://www.minimax.io/blog)：现行页或后续模型项目无法证明 04-22 覆盖。需各机构受限的当期技术目录，或可核日期的具名公开原件，再分别只补目标行。
- [Seed](https://seed.bytedance.com/en/public_papers)：两类型共实到 49 条但目录声明 83，真实缺的是过滤、分页或归档未能判定。需要恢复能解释 47/52 与 2/31 差额的官方历史页，或具名的同窗技术发布；decoupleQ 的既有正面证据不跟随重跑。

窗外（不阻塞本窗）：Phi-3 为 04-23 官方发布，[Hyper-SD 与 Instruction Hierarchy 的 arXiv](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new) 也是源日 04-23；Instruction Hierarchy 的早作者公告按 04-20 BJT 先核，Hyper-SD 则区分预先制备/发布的 checkpoints 和正文。OpenELM 的 arXiv 在源日 04-24，不能以 Apr22 UTC 提交转入本日；这些线索按各真实窗口去重。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

对照原公告、精确版和 NFDM 联合日期依据，检查各候选的试验条件与处置、修订、撤回和分层排除。查到 Lean Copilot 2023 年正式工作坊原稿，旧自主完成比例与人工步骤不重算，本日只审新前提检索接口和新增聚合。核对 MoMA 制品、Hyper-SD 项目 README 和后续正文的区别。主会话写入 Ch76 与 Ch24，报告作者独立核对实际段落、原文及两侧衔接：最终有序检索没有让位给草稿，NFDM 训练能抽中间状态不等部署免数值求解；写后通过。
