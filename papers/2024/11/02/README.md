# Daily Research — 2024-11-02

**规范：** V3
**窗口：** 2024-11-01 ～ 2024-11-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T17:29:41+08:00

## 1. 结论

当时 arXiv 的 11 月 1 日原始公告榜可以恢复。系统侧最有辨识度的是两个问题：视觉上下文很长时，KV 压缩的预算应该按哪一层、哪部分 token 分配；重复 Decoder 层怎样减少本来不必要的同步。两篇论文分别改了**保留哪些状态**与**何时交接状态**，不能把 RDU 的 decode 数字、VLM GPU kernel 分段数字或权重压缩质量互相换算。

本表入选 24 个材料家族：22 篇新论文、1 篇重要修订和 1 组接口发布，均已完成相应证据审阅和独立复核。Ch14 整合因子正则与注意力乘积谱的关系，Ch63 整合 kernel 实例级可重放资格；实际写入已独立回读。机构历史入口可恢复程度不同，暂停范围与 §5 保留边界均不支撑全覆盖断言。

## 2. 来源覆盖

查询与分层处置见 [当日发现记录](../_sources/daily-20241102/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)与 [News RSS](https://openai.com/news/rss.xml)具名日期核查；ChatGPT search 为北京时间 10-31 | 已检查 | 限可恢复且相关的官方事件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和 [11-01 API 说明](https://platform.claude.com/docs/en/release-notes/overview#november-1-2024)，两个接口变化合并一项；同时期 News 确认窗内靶向监管文章只属政策讨论 | 已检查 | 不倒填 11-13 的模型扩展或 12-17 的 GA |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/)、[Google Research Publications](https://research.google/pubs/)、[11 月官方 blog](https://research.google/blog/2024/11/)限定主线查漏；核对 arXiv 当窗关联作者家族 | 受阻 | 指定 Google/OpenReview 家族按用户要求停查；未恢复本窗完整的日级论文目录 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及 10-18／12-12 FAIR 具名发布夹窗；MIT/Meta DC-Spin 合并到同一 arXiv 家族 | 受阻 | 滚动站点没有恢复完整本窗 FAIR 目录 |
| SRC-QWEN | [Qwen 官方 Blog 第 5 页](https://qwenlm.github.io/blog/page/5/)及具名 Qwen2.5／Coder 发布；本窗夹在 09-19 与 11-12 技术发布之间 | 已检查 | 范围限官方可见技术刊目 |
| SRC-DEEPSEEK | [API changelog](https://api-docs.deepseek.com/updates/) 09-05 与 12-10 V2.5 夹窗；[机构入口](https://www.deepseek.com/)未发现具名窗内技术事件 | 已检查 | 不将后续模型或 2024-11 以外发布前移 |
| SRC-MOONSHOT | [Kimi 发布记录](https://platform.kimi.com/blog/posts/changelog)历史段、[MoonshotAI](https://github.com/MoonshotAI)具名工件查漏；没有可确认的本窗项目机制 | 受阻 | 2024-11-01 对应模型研究／技术发布目录没有恢复 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停全部源与关联/不可拆分家族，不访问、不从其他入口恢复 | 受阻 | 仅用户授权恢复才重开本源和本日 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 [AutoGLM](https://www.zhipuai.cn/v1/autoglm)指认；AutoGLM 产品披露和论文公告不能混为同一事件 | 受阻 | 旧日级 Research 目录未恢复；窗内未认领该论文 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)的 2024 英文 API 当页夹窗 10-27／11-04；同年的技术文章 p0 跨窗两项，原查询见发现记录 | 已检查 | 英文官方可访问目录切片；不外推其他语言目录 |
| SRC-BAIDU-ERNIE | [技术入口](https://ernie.baidu.com/blog/zh/)与 [千帆 2024-11](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)，11-01 专属服务新增加速器枚举，没披露新的调度/隔离语义 | 受阻 | 明确配置事件不入选；完整历史模型技术目录未恢复 |
| SRC-XIAOMI-MIMO | [首代 MiMo 官方发布历史](https://github.com/XiaomiMiMo/MiMo)始于 2025 年 4 月 | 不适用 | 不是 2024-11-01 的来源，不外推小米其他团队 |
| SRC-MINIMAX | [英文研究](https://www.minimax.io/blog)、[中文研究](https://www.minimax.cn/blog)、[Agent 技术博客](https://code.minimax.io/docs/techblog)及具名 Video-01／MiniMax-01 原件查漏 | 受阻 | 可访问原件均窗外，未恢复本窗完整历史刊目 |
| SRC-ARXIV | [当时 `cs/new`](https://web.archive.org/web/20241101122805id_/https://arxiv.org/list/cs/new) New 424、Cross 71、Replacement 418；按 12 类狭义主题、同义表达和候选相关原公告补检至页末 | 已检查 | 暂停家族、规范排除的主题均不进入筛选；公告不等全球首发，具名早稿已单列 |
| SRC-OPENREVIEW | 仅为已发现的 [LongPPL](https://iclr.cc/virtual/2025/poster/28884)、Belief State Transformer、DisentangledSSL、Weight Decay、SelfCodeAlign 等核具名公开记录，不反向扫描会议 | 已检查 | 指定暂停家族未访问；已定位根稿摘要的同核心早发不重复纳入，未宣布早晚 PDF 逐字等价 |
| 表外：[Physical Intelligence](https://www.pi.website/blog/pi0) | 只核 arXiv #390 对应作者 2024-10-31 首发原件，正文已有 flow action expert | 已检查 | 这是具名去重，不启动每周来源扫描 |
| 补检：[DataCite](https://api.datacite.org/) | `arxiv.content` 本窗 UTC 登记范围一页 937 项及具名 DOI；联合官方榜单与日程用于日期、事件和身份校准 | 已检查 | 登记总数不是本次筛选数，也不是全球首公开的独立证明 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [VL-Cache](https://arxiv.org/html/2410.23317v1) | 2024-11-01 | KV 预算按层内后视觉 attention 稀疏度和 token 重要度分别配置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留视觉 workload 的局部压缩对照 |
| [Sparse Contextual Bigrams](https://arxiv.org/html/2410.23438v1) | 2024-11-01 | 相关预训练转移可跳过玩具模型中启动信号的高样本阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用数据生成与优化条件 |
| [Smaller Large Language Models Can Do Moral Self-Correction](https://arxiv.org/html/2410.23496v1) | 2024-11-01 | 小型对齐模型在选定社会偏见任务上可反驳仅凭参数量判断自纠能力；2 + 1 + 2 = 5 | 深入完成 | 仅报告：有受控提示的窄反例，非模型安全保证 |
| [From Context to Action](https://arxiv.org/html/2410.23555v1) | 2024-11-01 | 网页交互上下文的历史长度与观测截断分别改变 OOD 候选读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限固定 WebLINX 协议 |
| [Select and Pack Attention](https://arxiv.org/html/2410.23608v1) | 2024-11-01 | 将可变数量的重要 patch 重新打包，避免让组内 padding 吃掉 attention 稀疏收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定可监督视觉主干与检测/识别任务 |
| [PICKER](https://arxiv.org/html/2410.23661v1) | 2024-11-01 | 幂等资格可依 kernel 调用的具体读写范围而变，不能只按 kernel 类型决定重放；2 + 2 + 2 = 6 | 深入完成 | 整合 `PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gpu-sharing-的语义不同) |
| [Kernel Looping](https://arxiv.org/html/2410.23668v1) | 2024-11-01 | dataflow RDU 把可重复的已融合层调用收进单 kernel 的流水外循环，减少层边界同步；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Weight Decay Induces Low-Rank Attention Layers](https://arxiv.org/html/2410.23819v1) | 2024-11-01 | 在有界理想轨迹下给出因子平衡到乘积核范数正则的动态联系，并测了独立 attention decay 的反退；3 + 2 + 2 = 7 | 深入完成 | 整合 `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#路由权重不等于独立的知识贡献) |
| [NoRa](https://arxiv.org/html/2410.23856v1) | 2024-11-01 | 区分不相干和错误的示例推理，检验自纠与清洁参照的不同作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依特定噪声/推理评价 |
| [Causal Reasoning on Narratives](https://arxiv.org/html/2410.23884v1) | 2024-11-01 | 固定因果标签后互换叙事顺序，另分离参数先验冲突；2 + 2 + 2 = 6 | 标准完成 | 仅报告：设计诊断，不授模型因果能力 |
| [BitStack](https://arxiv.org/html/2410.23918v1) | 2024-11-01 | 可装卸的多层权重残差工件独立控制驻留容量，而非每档生成一份量化工件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量/容量证据不证明部署速度 |
| [TransWeb-Edu](https://arxiv.org/html/2410.23956v1) | 2024-11-01 | 将同一高质量英语数据翻译成目标语言，验证数据来源而不是参数是否先限制多语预训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同源合成在四种语言的有限分布 |
| [Hidden Gaussian Structure of Diffusion Denoisers](https://arxiv.org/html/2410.24060v1) | 2024-11-01 | 条件匹配的分数近似区分早期或小容量泛化与过参数记忆；2 + 2 + 2 = 6 | 标准完成 | 仅报告：区分线性分数近似与完整生成分布 |
| [Nearest Neighbor Normalization](https://arxiv.org/html/2410.24114v1) | 2024-11-01 | 参考近邻把无条件吸引许多请求的 hub 倾向从检索分数中扣除；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只采用有参考集的校准结果 |
| [Constraint Back-translation](https://arxiv.org/html/2410.24175v1) | 2024-11-01 | 从已有优质回答反推其中满足的约束，而非先生成复杂约束再要求模型完成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：英语指令数据与评测的受限对照 |
| [DexMimicGen](https://arxiv.org/html/2410.24185v1) | 2024-11-01 | 双臂数据合成分别保存独立、时序与严格协调阶段的约束，而非各臂独立重放；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟数据向实机转移受数字孪生和窄任务限制 |
| [SelfCodeAlign](https://arxiv.org/html/2410.24198v1) | 2024-11-01 | 开放代码模型既出题又出可执行测试，以成对执行过滤产生自己训练分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：新论文的同模型对照，不重复计旧权重 |
| [Length-Induced Embedding Collapse](https://arxiv.org/html/2410.24200v1) | 2024-11-01 | 用长度受控语义样本与过平滑分析解释长嵌入挤压，提供 temperature 对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不以局部温度替换通用检索/切块策略 |
| [DEMO: Decomposed Motion Conditioning](https://arxiv.org/html/2410.24219v1) | 2024-11-01 | T2V 的静态外观与运动有不同条件和监督，且仍不支持文本指定的串行动作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄视频生成对照，不等 world state |
| [Lina-Speech](https://arxiv.org/html/2410.23320v1) | 2024-11-01 | 递归 codec 生成中提示信息可进入初始状态，不等同于扩展显式 KV 上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语音表示与状态成本，不采适配步骤 |
| [All or None](https://arxiv.org/html/2410.23501v1) | 2024-11-01 | 划出同 next-token 分布下可辨识的投影线性性质与不可辨识坐标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定定义与子空间 |
| [DC-Spin](https://arxiv.org/html/2410.24177v1) | 2024-11-01 | 训练使用两套 codebook 分担音素不变量与其余信息；读出以任务和代理一起验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定模型与语料的 tokenizer 对照 |
| [Faster Neighborhood Attention v3](https://arxiv.org/html/2403.04690v3) | 2024-11-01 | 重要修订（Replacement）：新增固定窗口算术强度边界，以及合并前后向和训练估算；不重复评分 | 深入完成 | 仅报告：限视觉 kernel、精度、窗口与训练剖面 |
| [Claude API — PDF 与 Token Counting](https://platform.claude.com/docs/en/release-notes/overview#november-1-2024) | 2024-11-01 | 把可接受输入格式与客户端预检/服务端执行接口分开；2 + 2 + 1 = 5 | 标准完成 | 仅报告：初始 API 可用范围，不承诺计数语义或后续兼容 |

## 4. 证据与知识整合

### [VL-Cache](https://arxiv.org/html/2410.23317v1)

exact-v1 §§3–5 与 Appendix A.4。用最后视觉段之后的查询行估计对历史 KV 的关注，先按各层稀疏度定预算，再在层内排序和驱逐，不按层编号固定减少。Figure 5/Table 2 以多个 VLM、COCO Caption/DocVQA/MathVista 对比满缓存、H2O、StreamingLLM、PyramidKV；命中率与任务分数是两类证据。§5.2/Table 3 的固定 100 输出 token、合成输入与 static batching 对照中，decode 的加速被未缩短的 prefill 稀释，评分和驱逐还增加 prefill 成本。这是分段 kernel profiling，不含真实排队、提前结束等因素；不据此采纳线上倍数、输出近无损或部署 SLO。

### [Sparse Contextual Bigrams](https://arxiv.org/html/2410.23438v1)

exact-v1 §§2.1–2.3、3–4、5/Figures 1–2、Appendix A。SCB 中末 token 选择稀疏历史位置的分布，再经全局转移矩阵生成标签；单层线性 Transformer 配专用预条件、投影和近端更新，冷启动先建立相关信号，再进入更省样本的恢复阶段，且还需最后的舍入。§4 要求预训练与下游目标具有非平凡相关，不能类比任意预训练规模回报；softmax 对照仍是在同 SCB 数据，不证明现代语言模型优化走同轨迹。

### [Smaller Large Language Models Can Do Moral Self-Correction](https://arxiv.org/html/2410.23496v1)

exact-v1 §§2–3/Figures 1–3、Limitations。作者用 Winogender/BBQ 及不同具体度提示，对比初次回答、显式自纠和加入解释；若干与安全对齐相关的小模型在具体提示下也可改变偏见读出，足以否定对这些设置使用单一 22B 容量门限的做法。对抽象规范、具体提示、规模差异和架构的鉴别未完全隔离，偏见基准也不测多轮实际伤害、工具权限或可靠的普遍纠错，不据以采用模型安全性结论。

### [From Context to Action](https://arxiv.org/html/2410.23555v1)

exact-v1 §§4.1、4.3、5–7/Figure 3、Table 2。WebLINX 的 2,337 条演示固定训练及 OOD 分组，保留观测元素召回结果：MiniLM 的历史从 5 到 10 turns 改善候选 Recall@10，15 turns 回退；更长的元素文本在所测截断对照中通常更好。不是越长越好，也不能把离线观察/候选读出当在线任务通过率或任意外部交互能力。这里只讨论表示预算与读出测量。

### [Select and Pack Attention](https://arxiv.org/html/2410.23608v1)

exact-v1 Methodology、实验 Tables 1、6–7。受监督的小门先找出重要 patch，把不同图像的保留 token 打包但限制 attention 只连接同图像，再拼回分层视觉主干。Mask R-CNN 对照用 BDD100K 与稀疏切片，GPU 是 L40S；作者另指出太早选择会丢信息。FLOPs 是检测网络的计数，但吞吐只测 backbone；标签、重新打包以及下游完整路径成本不能从 FLOPs 中省去，因此不把本结果外推成 LLM prefill/decode 或 E2E 加速。

### [PICKER](https://arxiv.org/html/2410.23661v1)

exact-v1 §2、§5、§7/Tables 2–4、Figure 8。是否可重放取决于这次调用是否覆盖仍需读取的旧值；PICKER 用指定实参下的可能读写范围作比真实必要条件更保守的判定，拒绝有重叠或不明的调用。六种 GPU 应用轨迹共 18,217 次调用，未观测误放行；真正可重放的 14,418 次中，2,673 次被错拒（18.54%），PyTorch／TensorRT 的错拒率更高。案例的 TVM DNN checkpoint 和代表性抢占组合不是生产 LLM E2E SLO。启动前验证、误拒和退回保存状态都有成本。该单次调用资格原未在 Ch63 的合法停点/抢占取舍中明确，已把它与执行策略的界面写入「GPU Sharing 的语义不同」，独立回读核对了前后停点策略、内存别名例子和不覆盖外部副作用的边界。

### [Kernel Looping](https://arxiv.org/html/2410.23668v1)

exact-v1 §§2–4/Table 2、Figures 1–2、11。编译器匹配可共享程序结构的重复层，在一条 SN40L RDU kernel 的流水中推进迭代，允许计算、传输和同步排布跨层接续；不能把技术名词当普通 GPU persistent kernel。以相同 RDU 开关对照支撑层边界变化；DGX H100 的 TensorRT-LLM 对照是不同硬件和执行组织，报告的是稳态 TPOT/Decode，不含 Prefill、队列或统一在线 SLA。Ch49 已具体说明小模型/微秒目标下 launch、层间交接、同步和 buffer lifetime 共同决定执行计划，保留论文作为这条约束在 RDU 上的实例，不因硬件倍率重写 Ch49。

### [Weight Decay Induces Low-Rank Attention Layers](https://arxiv.org/html/2410.23819v1)

exact-v1 §§3.1–3.5、§4.1–4.3、Appendix B/E。分解因子的 Frobenius 正则可在平衡因子处对应乘积的核范数，Thm 3.3 的局部最优对应限因子可实现的秩集合。Thm 3.4 分析因子有界的连续梯度流，指数收敛的是正则差距，不是所有真实训练的矩阵秩或任务 loss；AdamW 讨论依赖额外近似和收敛参数。§4.2 Table 1 用 125M、Pile 10B tokens，单独改变注意力与 MLP decay 可见过强 attention decay 的 PPL 反退；另有 associative recall 和 ViT 对照。表题与正文分别写 5 与 3 seeds，不能把不一致的分母用于推断统计显著性。已将等 L2、因子平衡、乘积谱与实际压缩分账写入 Ch14「路由权重不等于独立的知识贡献」，不另改 Ch28；写后已按原文和相邻“权重谱不等输入谱”段独立检查，无推理等价或配方外推。

### [NoRa](https://arxiv.org/html/2410.23856v1)

exact-v1 §§3–5/Tables 1、3，Appendices E–F。测试条件是 3-shot；保持示例的任务结构后插入无关或不正确的推理步骤，GPT-3.5-turbo-0613 主对照及若干替代模型，任务各 300 问、每题重复五次。部分无外部证据的自纠低于直接基线；用一条干净 rationale 后的筛选再多路生成不能与原生成预算视为等同。此结果约束对受污染示例的诊断，不证明可自动辨别真实世界错误。

### [Causal Reasoning on Narratives](https://arxiv.org/html/2410.23884v1)

exact-v1 §§3–5/Figures 2–5、Table 1。GPT-4/Claude 3.5 Sonnet 的合成叙事试验独立改变事件呈现顺序、链长、参数先验是否与给定因果一致；同一叙事标签不因文章倒叙而变化。显式图辅助可改善一些条件，朴素 CoT 并不总有效；半合成/真实例仍依赖叙事生成及图标签协议，不能推出模型有真实因果识别能力，也不能据自报图便认可因果解释。

### [BitStack](https://arxiv.org/html/2410.23918v1)

exact-v1 §§2–3、Tables 1–3、Figure 6、Appendix A.4–A.5。激活感知分解与符号/低秩残差把单张权重变为可递增装入的小块；全局排序只近似权衡逐块影响。对 Llama 2/3/3.1 基座 7/8B–70B 用相同 WikiText2 取样校准，按不超过 GPTQ/AWQ 基线体积取档，比较 PPL/六项零样本，极低比特处有优势、温和压缩时优势并非一致。不同介质、块传输、解压重建、基座速度和实际可用 RAM 都另行计费，附录未给生产推理加速、SLO 或端侧通用保证。

### [TransWeb-Edu](https://arxiv.org/html/2410.23956v1)

exact-v1 §§2–5/Tables 8–11 和 Limitations。FineWeb-Edu 英文源译成法德西语，训练 1.3B CuatroLLM；训练不要求把平行文档拼成每个配对样本。与替代 corpus 配方的有限对照分离了通用网页、机翻与少量后期任务语料，机翻帮助所测多语任务，但普通网页对 QA/摘要仍有价值。强商用基线模型、token 数、语言配比不等价；四种相对高资源语言不能担保低资源语言，全部翻译+训练和本地文本核验计费。

### [Hidden Gaussian Structure of Diffusion Denoisers](https://arxiv.org/html/2410.24060v1)

exact-v1 §§2–5/Figures 2、5–9 和 §6。先将 EDM 的各噪声水平去噪器拟合为线性映射，再与由数据均值、协方差算得的 Gaussian 去噪器比较；固定模型调样本量、固定样本调容量，再比较早期和后期。FFHQ 等选定图像数据上，低容量或泛化分支的线性近似更接近该 Gaussian 基线；小样本高容量训练后期更偏向记忆。仅支持特定尺度的分数拟合和数据矩归纳倾向，不证明真实生成过程是 Gaussian、泛化已解决，或简单线性系统能替代扩散模型。

### [Nearest Neighbor Normalization](https://arxiv.org/html/2410.24114v1)

exact-v1 §§2–3、5/Tables 1–2、Appendix B–C。对比编码器下，某些候选对许多 query 都有高相似度；用参照 query 的局部近邻估计候选普遍受欢迎度，再对当前相似度作校正。COCO/Flickr30k 双向 Recall@1、CLIP/BLIP/ALBEF/SigLIP/BEiT 有限条件对原模型和 DBNorm，参考库来自训练段，超参另取划分。差异并非重新训练或全部衡量偏差，更换分布时要重验；不是合并语义/权限指标，参考库和排序开销仍在。

### [Constraint Back-translation](https://arxiv.org/html/2410.24175v1)

exact-v1 §§2–3/Tables 1、3、Appendix A–C。反向工作从有人选定的较好回复提取其已满足的格式等约束并组合，以减少“先出难题、模型却答不对”的噪声；模型和约束对照在 IFEval/FollowBench 的严格/宽松指标分报。由评估模型标记的流利、连贯与总体约束满足不是同一指标，语义、英语范围、复杂约束种类及合成分布仍受限；不推出任意现成回答都能反推无泄漏训练约束。

### [DexMimicGen](https://arxiv.org/html/2410.24185v1)

exact-v1 §§IV–VI/Tables I–III、Figures 2、6。数据生成按任务约束区分双臂独立、时序与协调阶段，在模拟中以物体位姿重用小量示范，再过滤不满足约束的轨迹。三种模拟形体、9 个任务与同 1,000 轨迹的 demo-noise 对照，提供比简单增加动作噪声更有信息的样本；实机只验证数字孪生转移的两色杯条件，不能用 21K 模拟条目数扩大真实性。模拟、标注协调和验证均付费，任意机构或非示范范围没有结论。

### [SelfCodeAlign](https://arxiv.org/html/2410.24198v1)

exact-v1 §§2–4/Tables 1、9–11、Appendices A–C。用同一基模型产生概念、任务与候选答案/测试，选择在隔离执行环境中通过的配对做 SFT；对照包含匹配到 74k 的 GPT-3.5 蒸馏数据、不同 seed 筛选与概念步骤。有限代码任务 pass@1 衡量给定测试，不等测试独立、代码正确或无泄漏；生成、执行隔离、风险审核都要计费。旧 StarCoder2-Instruct 作为同家族早期工件；本次只认论文中新底座的可复查数据过滤/蒸馏对照，未审独立部署代码。

### [Length-Induced Embedding Collapse](https://arxiv.org/html/2410.24200v1)

exact-v1 §§2–4/Figures 1–4、Tables 1–3、Appendix E。控制部分语义后比较不同长度的表示，并跟踪注意力过平滑与嵌入向量趋同；仅调 attention softmax 温度与 query、doc 分侧对照。MTEB/LongEmbed 异构任务改善不大且并不一致，不能由一个上界解释所有架构、池化和上下文分布，更不是无限长度可辨或检索性能保证。

### [DEMO: Decomposed Motion Conditioning](https://arxiv.org/html/2410.24219v1)

exact-v1 §§3–5/Tables 4–6、Figure 4。固定模板分析文本编码对不同词性变化的敏感度，再分开外观和动作条件，对照运动监督消融、参数增加和继续微调。EvalCrafter/VBench 等包含不同读取协议；短视频局部运动改进不等按指令逐段完成动作，作者展示先后动作被同时生成的反例。不以生成视频指标声称已有环境状态、控制能力或普适动作理解。

### [Lina-Speech](https://arxiv.org/html/2410.23320v1)

exact-v1 §§3–6/Tables 1–2、Figure 3。递归 GLA 把历史压进有限矩阵状态，显式输入长度受训模型限制但适配信息可由初始状态表示。研究对 LibriTTS/Expresso 等场景与 self-attention 比较，RTX 4090 小 batch 时 self-attention 可略快，较大 batch 下才显示吞吐优势；MOS、WER 和局部硬件测试不等自然度、人身身份保证或产品 SLO。这里只保留表示、状态与吞吐取舍。

### [All or None](https://arxiv.org/html/2410.23501v1)

exact-v1 §§3–5/Theorem 5、Propositions 14–15 和 §6。同 next-token 条件分布确定的是有效复杂度下的一类等价映射，不是逐坐标权重；一些可归约到定义中投影子空间的线性关系具有不变性，超出投影空间的平行性没有同一保证。理论可约束解读 probing，但未在真实模型和干预上证实广泛规律。

### [DC-Spin](https://arxiv.org/html/2410.24177v1)

exact-v1 §§3–4/Tables 1–3、Figure 3、Appendix B。训练让主要 codebook 较一致地保留语言内容，辅助 codebook 分担其他信息，检验的是语音 LM 与恢复任务的不同读出。固定 150M 的部分比较区分 tokenizer 贡献；不限资源表并无同等预算，chunk 推理和 n-gram 可预测性只是所测协议下的成本/代理结果，不能代替语义和声学质量两边的回归。

### [Faster Neighborhood Attention v3](https://arxiv.org/html/2403.04690v3)

当时 Replacement #598 的精确 v3。与 v2 区分：融合和按 threadblock 组织邻域的机制早已有；新增 §3.5 在忽略部分开销的矩阵乘/访存模型下说明，固定邻域大小时，即使融合，随输入尺寸扩大也不继承稠密融合把算术强度推高的渐近趋势。Appendix B Table 4 增加了 FP16 前+后向，最差用例仍有反退；Table 8 的 NAT/DiNAT 训练时间是一次 warmup 与一次 benchmark epoch 外推 300 epochs，且无 fused backward 的 positional bias 支持，不是完整 300 epoch 实跑。保留这版对固定窗口和端到端训练是否省时的限定；不挪用稠密 FlashAttention 或不同硬件的性能倍数。

### [Claude API — PDF 与 Token Counting](https://platform.claude.com/docs/en/release-notes/overview#november-1-2024)

当日官方条目明确是把 PDF 能力提供给当时新版 Sonnet 3.5，并在实际 Message 前提供 token 数估计。11-13 才扩展到所有同系模型，12-17 才列为正式可用；现行 API 页的参数及后端行为不能倒填。发布没有披露 PDF 解析质量、对实际账单/上下文上限的一致性测量、准确性或容量保证；也不能由“发送前可数”推断缓存或 tokenizer 实现。属于这一版本可用能力的历史事实，非 Books 长期机制。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅在取得指定原件或权限时重开受影响切片。

外部保留项：腾讯混元及关联/不可拆分家族与指定 Google/OpenReview 家族仅在用户授权后重开；不支撑覆盖或正面采用。Google/Meta/Moonshot/Z.ai/Baidu/MiniMax 的 2024-11-01 官方原始论文/技术日档剩余切片仍有缺口；可用于定点恢复的是原日期目录、同时期快照，或具名原始论文/发布正文及可界定窗口的公告字段，而不是当前首页或第三方报道。断限只影响这些切片，不否定已恢复的当时 arXiv 公告。

窗外去重见发现记录：π₀、ALISE、LongPPL、Belief State Transformer、DisentangledSSL 和 IC-LoRA 不作为本窗同核心首次公开。LongPPL、Belief State Transformer、DisentangledSSL 的主要机制已经存在于早稿的日期见证；若以后有证据指向 11-01 发布添加了改变设计判断的特定章节或实验，只用对应的确切早版附件定点比较，而不重新运行本日发现。

## 6. 复核

复核者：主任务日级复核（与 `nov02_author` 分离）；`nov02_author` 独立于书稿写入者核对了实际 Ch14、Ch63 和相邻段落。

结论：通过

核 24 个拟入选家族的主张、精确版本及 Books 处置，回查原榜三段、早稿/制品的日期角色和重点修订 #598（固定窗口、前后向测量、一轮训练外推）。对 #1、#2、#21、#85、#273、#312、#386、#899、#913 分层抽检；#839 的撤回不入候选。复核未用摘要关键词代替准入，也未逐条处理非相关原榜/修订。收窄 VL-Cache 的速度主张到合成静态批协议，订正 PICKER 错拒分母；5 分自纠项只定点核对其与早期固定 22B 门槛矛盾的协议和反例，不推广到能力或安全性。其余 5～6 分按标准范围，Ch63 的 6 分触发已确认知识缺口。验实 Ch49 已有交接成本判断及两处写入的长期增量。V3、Markdown 和差异检查通过；覆盖限制仍按 §2、§5。
