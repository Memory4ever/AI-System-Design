# Daily Research — 2024-08-01

**规范：** V3
**窗口：** 2024-07-31 ～ 2024-07-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:33:41+08:00

## 1. 结论

这天最稳的两个机制分界是**读到多少历史**不等于**每条历史读多少坐标**，以及**当前 token 可以提交**不等于**未来 token 的深层状态已准备好**。ThinK、A2SF 和 early-exit runtime 分别改变了这些预算中的不同一项，不能从局部等质量或少算层数直接推出线上净收益。Gemma Scope 的贡献是把外部研究从单点自训练字典推进到可下载的多位点对照，不是当日发明 JumpReLU，也不意味着学到的特征已经能跨层对齐。Anthropic 的作者阶段性结果提醒，命名一个常亮特征不等于量到了这个概念的漏检率。

本窗筛选后保留 26 个唯一材料家族（3 个机构披露/发布、20 个 arXiv New、3 个重要修订），逐项完成相应深度的原文核对。原榜 298 New、38 Cross、230 Replacement 是未收窄的原始事件数，不是候选数。Books 整合 1 处：Ch45 的同请求 Key mask 与读取选择；其他材料的已有覆盖或仅报告见 §3–4；不把本日披露当成后发论文、生产基准或安全证明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)按 `pubDate` 换算本窗，查到相邻 07-25 与 08-06 记录之间；以官方检索补查 07-31 模型、语音系统与研究披露。 | 已检查 | 未发现落窗的新技术正文；不把产品 rollout 线索或后发系统卡当正式报告。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)的解释性目录和[作者索引](https://transformer-circuits.pub/) 2024 年 7 月条目，读同一篇署名说明及目标段落。 | 已检查 | 一份阶段性公开记录；不是整份成熟论文。 |
| SRC-GOOGLE-AI | [Research 7 月技术博客](https://research.google/blog/2024/07/)当月列表末端、[DeepMind Scope 发布](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/)与[开发者同日联合发布](https://developers.googleblog.com/en/smaller-safer-more-transparent-advancing-responsible-ai-with-gemma/)，沿作者链接分离三种 artifact；论文查漏并入 arXiv。 | 已检查 | 当前页面新挂的两份技报不作发布日证据；基座 2B 权重只有当日可得性与尺寸/兼容性差额。 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)邻窗与 [SAM 2 原发](https://ai.meta.com/blog/segment-anything-2/)定点对照；Llama 3.1 查原技术公告和原榜。 | 已检查 | SAM 2 机构首发不是目录重新标注日；Llama 3.1 后发 arXiv 不在本窗。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)完整可见序列按日期截断，后边界 Qwen2-Math 为 08-08。 | 已检查 | 可见官方博客无落窗候选，不推断其他渠道。 |
| SRC-DEEPSEEK | [官方 API 更新](https://api-docs.deepseek.com/updates/)从 08-02 context caching 核到 07-25 新 API；组织页主题补查。 | 已检查 | 相邻两条不并入本日；API 更新页不是所有历史报告。 |
| SRC-MOONSHOT | [Kimi 平台变更](https://platform.kimi.com/blog/posts/changelog) `2024年7月31日` 段，组织入口仅查相关模型/长上下文线索。 | 已检查 | MoonPalace、缓存管理翻页与计算器不改变缓存身份、复用语义或回收机制。 |
| SRC-TENCENT-HUNYUAN | 用户暂停检查；与暂停对象不可分割的材料同样不处理。 | 受阻 | 授权排除，不用任何替代入口，不等待外部证据。 |
| SRC-ZAI | 首查[官方研究目录](https://www.zhipuai.cn/zh/research)，核 [GLM-4 仓库](https://github.com/zai-org/GLM-4)公开节点与 arXiv 2406.12793 v1/v2 表 6；当前发布说明仅作近窗定点检索。 | 已检查 | 技报修订未带来新的 NCB 实验结论；当年门户未完整归档，§5。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)及[研究 Blog](https://seed.bytedance.com/en/research)，2024 年分类目录 API 按英文/中文、论文/Blog 页 `0 → 20 → 40`（按返回 `has_more` 停止）。 | 已检查 | 只断言现目录可见发布，不把 ByteCheckpoint 目录时钟当 arXiv 新事件。 |
| SRC-BAIDU-ERNIE | [文心技术入口](https://ernie.baidu.com/zh)和[千帆历史更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，按 07-31 文心模型与训练/推理限定查询。 | 受阻 | 当前门户/文档无可恢复的窗内技术目录切片，§5。 |
| SRC-XIAOMI-MIMO | [官方首代 MiMo 仓库](https://github.com/XiaomiMiMo/MiMo)与[官方论文列表](https://mimo.xiaomi.com/)的首代记录。 | 不适用 | MiMo 来源后于本窗。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)及[官方论文仓库](https://github.com/MiniMax-AI/MiniMax-AI.github.io)用 07-31、abab、长上下文和生成技术限定。 | 受阻 | 现行站点不能证明完整保留 2024 旧技术日档，§5。 |
| SRC-ARXIV | [7 月 31 日 `cs/new` 原榜](https://web.archive.org/web/20240731015335id_/https://arxiv.org/list/cs/new)三段全恢复，以 12 类主题交叉收窄、题摘语义复筛；版本/近窗隔离及抽检样本见[来源底稿](../_sources/daily-20240801/DISCOVERY.md)。 | 已检查 | 使用公共列表公告日；不把提交日期、宽榜结果或后发版本当首次公开。 |
| SRC-TENSORRT-LLM | Gemma 2 2B 公告明确提及兼容性，定点核[0.11](https://github.com/NVIDIA/TensorRT-LLM/discussions/1970)、[0.12](https://github.com/NVIDIA/TensorRT-LLM/discussions/2167)及[发布说明](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/release-notes.md)目标支持条。 | 已检查 | 没有当日可证的独立执行机制变更；不把 Google 的兼容性描述当实测速率。 |
| SRC-LLAMA-CPP | Gemma 2 2B 端侧兼容性触发；核同期 [Gemma2ForCausalLM 支持记录](https://github.com/ggml-org/llama.cpp/issues/8195)与当日[合作方说明](https://huggingface.co/blog/gemma-july-update)。 | 已检查 | 通用 Gemma 2 适配先于本日；不推断所有量化后端、版本行为或性能。 |
| SRC-LM-EVAL-HARNESS | A2SF/AST 的评价协议触发，定点读取[A2SF v1 §4.1](https://arxiv.org/html/2407.20485v1#S4.SS1)与 [AST v1 §6.1](https://arxiv.org/html/2407.20584v1#S6.SS1)归属；不全扫 release。 | 已检查 | 这里只依作者原文协议，不声称本日 harness 新机制或本地复现。 |
| 表外：[CoLLAs 2024](https://lifelong-ml.cc/Conferences/2024/acceptedpapers) | 仅核 DAAG/ARCLE 的主会身份及公开材料邻窗，不把会议日期范围当论文首公开。 | 已检查 | DAAG 使用原榜 v1；ARCLE 的环境本身早于本窗。停点和日期角色见底稿。 |
| 补检：[Hugging Face 仓库/合作方](https://huggingface.co/blog/gemma-july-update) | 只核 Gemma 三项身份、历史卡及 artifact；通过 Meta/Google 作者公告定点判窗外高相关同族，不扫 Papers 站。 | 已检查 | 历史提交仅支持其文件状态，不把今天的模型卡、license 或 hosted path 倒填。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemma Scope](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/) | 2024-07-31 | 单点字典依赖自训 → 同一冻结模型的多层/位点权重成为可复查资产；2 + 2 + 2 = 6 | 深入完成 | 仅报告：公共资产的历史边界，不新增表示因果定律 |
| [ShieldGemma 发布](https://developers.googleblog.com/en/smaller-safer-more-transparent-advancing-responsible-ai-with-gemma/) | 2024-07-31 | 通用生成器内置约束 → 分离输入/输出文本策略分类且有不同尺寸；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的 policy、sensor、enforcement 分责 |
| [Circuits Updates – July 2024](https://transformer-circuits.pub/2024/july-update/index.html) | 2024-07-31 | 激活例只能查条件精度代理 → 先找高概念相关样本再查不激活反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：阶段性评估，未获得总体敏感性或成熟语义解释 |
| [BadRobot](https://arxiv.org/abs/2407.20242v1) | 2024-07-31 | 文本安全作代理 → 在具身栈中需要分别核语言/计划和执行约束；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)的执行回路与 safety envelope |
| [Matryoshka-Adaptor](https://arxiv.org/html/2407.20243v1) | 2024-07-31 | 黑盒向量不能重训 → 输出侧学习多宽度表示并区分弱监督与任务标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测检索与索引预算，不等 API 或线上节省 |
| [Learn while Unlearn](https://arxiv.org/html/2407.20271v1) | 2024-07-31 | 定向遗忘可能破坏生成 → 对照近邻保留与逐样本停止，分开验遗忘代理和通用能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：经验缓解，非精确删除 |
| [An Efficient Inference Framework for Early-exit Large Language Models](https://arxiv.org/html/2407.20272v1) | 2024-07-31 | 单序列早停 → 同轮批按最后一项合格才能停并填补深层历史；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-CONTINUOUS-BATCHING` [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md)的不同深度、调度和缓存取舍；具体旧方案留报告 |
| [BRIDGE](https://arxiv.org/html/2407.20341v1) | 2024-07-31 | 全局图文余弦 → 视觉区域经映射参与参考无关的 caption 评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评价器局部对照，不把相关性当语义真值 |
| [CoMMIT](https://arxiv.org/html/2407.20454v1) | 2024-07-31 | 视觉、语言同 LR 并不产生相同学习进度 → 用逐组件优势量协同调 LR；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相对进度是代理，不取代模型/优化器验证 |
| [A2SF](https://arxiv.org/html/2407.20485v1) | 2024-07-31 | causal 旧 token 得到更多计分机会 → 衰减历史累计改变同预算驱逐；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)的 decay/observed-attention refresh 与时钟、预算审计 |
| [HiNM gyro-permutation](https://arxiv.org/html/2407.20496v1) | 2024-07-31 | 单级 N:M 只能给固定稀疏度 → 粗粒度裁列与 N:M 共存时必须协调入/出通道和稀疏消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：旧模型/特定 kernel 消费边界 |
| [Interpreting and Mitigating Hallucination in MLLMs through Multi-agent Debate](https://arxiv.org/html/2407.20505v1) | 2024-07-31 | 把 POPE 标签当真值 → 复核后各推理流程在同类问答中的分数差随标签而变；2 + 1 + 2 = 5 | 深入完成 | 仅报告：不采 slow/divergent-thinking 的因果解释 |
| [Adaptive Sparse Trainer](https://arxiv.org/html/2407.20584v1) | 2024-07-31 | 一次剪枝锁死 mask → 稀疏重训早期仍允许权重恢复并用 dense teacher 保质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量与存储结果不代替运行 kernel |
| [EgoSonics](https://arxiv.org/html/2407.20592v1) | 2024-07-31 | 整段语义条件不足以保障局部时间对齐 → 帧信号条件进入音频谱生成，并独立测同步；2 + 1 + 2 = 5 | 标准完成 | 仅报告：音频生成单任务与其同步代理 |
| [SOAR](https://arxiv.org/html/2407.20635v1) | 2024-07-31 | 只有成功语言轨迹可学会浪费失败样本 → 分离语义子目标和视觉目标跟踪，再学习失败轨迹已到达状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实机比较窄于通用 VLA 和无监督安全闭环 |
| [JaColBERTv2.5](https://arxiv.org/html/2407.20750v1) | 2024-07-31 | 固定 query 扩占预算、后训练易损通用性 → 分开试动态 query 长度与前/后 checkpoint 平均；2 + 1 + 2 = 5 | 标准完成 | 仅报告：日语多向量对照，非跨语种规律 |
| [SynthVLM](https://arxiv.org/html/2407.20756v1) | 2024-07-31 | 定图生成描述不易筛掉视觉噪声 → 改为先选择文本后生成并筛对齐图像；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同架构训练对照受图像质量及筛选混杂 |
| [OmniBal](https://arxiv.org/html/2407.20761v1) | 2024-07-31 | 异质 VLM 的静态等层切分易失效 → 先稳住图文输入再 profile 分区和重算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md)的异质成本、分区与重算联合验收 |
| [DAAG](https://arxiv.org/html/2407.20798v1) | 2024-07-31 | 历史只能改标签 → 在保时空一致性的受限场景中改观测并独立校验奖励读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真经验扩增，不能把合成观测当真实 transition |
| [Breaking Agents](https://arxiv.org/abs/2407.20859v1) | 2024-07-31 | 单轮输出正常并不能限制累计副作用 → Agent 评估须包含累计工具使用与异常终止；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的轨迹、安全边界、确定性限额 |
| [Bella](https://arxiv.org/html/2407.20891v1) | 2024-07-31 | 多份全模型 ensemble 副本昂贵 → 冻结底座上用多组低秩扰动近似后验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练参数减少不等单路推理或校准保证 |
| [MoFO](https://arxiv.org/html/2407.20999v1) | 2024-07-31 | 全量微调易遗忘且原预训练语料不可得 → 以分区动量选择每步更新支持；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不把参数距离或稀疏写入当无遗忘/低显存 |
| [ThinK](https://arxiv.org/html/2407.21018v1) | 2024-07-31 | token 淘汰只决定历史行 → 以当请求可见 query 选历史 K 通道，保留 V 轴；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 同请求选择与读取](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#think-request-local-key-mask) |
| [Fast Multipole Attention v3](https://arxiv.org/html/2310.11960v3) | 2024-07-31 | 重要修订：旧分层读历史机制不重算；v3 新增 LRA 外部任务对照与更明确的每级结果诊断，不重复评分 | 深入完成 | 仅报告：新增有限基准不改变长期近远取舍 |
| [REFT v2](https://arxiv.org/html/2310.12670v2) | 2024-07-31 | 重要修订：旧分布式内存快照不重算；新增按副本自然冗余/优化器切分选择保护和新硬件对照，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md)对本地驻留、跨节点保护与一致恢复的分责 |
| [C-RAG v5](https://arxiv.org/html/2402.03181v5) | 2024-07-31 | 重要修订：两个 conformal 上界显示式修正 log 概率常数；不是重提 C-RAG，不重复评分 | 深入完成 | 仅报告：绑定公式版本与证明条件，未发现 Books 沿用旧错式 |

## 4. 证据与知识整合

### [Gemma Scope](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/)

`What makes Gemma Scope unique` 与[作者当日卡 a6a86235](https://huggingface.co/google/gemma-scope/commit/a6a86235ca4ee1ee177448178c06ffab9fc90958)交叉确认：Gemma 2 2B/9B PT 有跨层 attention、MLP 与 residual 字典，部分 27B PT 和 9B IT 只列选定 residual；不能理解为所有模型、所有宽度都全布点。2B PT 每层 16k/65k、9B PT 每层 16k/131k 是当日卡写得清楚的面；更宽字典只在选定位点。联合公告另指向可交互浏览与代码，作者公告报 400+ SAE、30M+ 有重叠可能的 learned features；它们不是 30M 个经验证的不同概念。训练开支是作者披露且排除蒸馏标签算力，不是外部下载后的实际成本。复用仍须绑定 base checkpoint、hook、字典宽度/稀疏度及数据/任务；高重构率与解释多义、跨层身份和因果参与是不同问题。卡上技报链接当时仍是 TODO；[旧 JumpReLU](https://arxiv.org/abs/2407.14435v1)与[后发技术报告](https://arxiv.org/abs/2408.05147v1)均不当本日方法证据。

### [ShieldGemma 发布](https://developers.googleblog.com/en/smaller-safer-more-transparent-advancing-responsible-ai-with-gemma/)

只用 `ShieldGemma` 发布段及同日[分发方说明](https://huggingface.co/blog/gemma-july-update#shieldgemma)：分类器对文本输入及生成响应面向四类政策，2B/9B/27B 是不同容量可选项；较小在线、较大离线是发布方定位，不是同 SLA 跑出来的延迟数据。发布图说明优化点 F1/AU-PRC 与不同 benchmark 口径，不能据此直接选生产阈值或认定跨语言、跨政策、跨分布等效。Ch72 的动态规则段已将分类证据和执行授权拆分：保各政策阈值/版本和误拒、漏检回归，分类分数不控制实体权限与副作用。本日没有使用次日 GCS 对象的训练/实验细节。

### [Circuits Updates – July 2024](https://transformer-circuits.pub/2024/july-update/index.html)

原帖的关键差别是条件反转：`P(概念在场 | feature 触发)` 高，不能推出 `P(feature 触发 | 概念在场)` 高（前者在原帖叫 specificity，含义近似精度，不是通常的真负率）。作者用 Claude 3.5 Sonnet 筛每个概念的 16 万个 128-token 片段，在 2048-token 上下文中看片段任一 token 是否触发；四个概念有一个样本不足，剩余三例看到了高相关但完全不激活。人核是 spot check；候选语料、标注器相关性、上下文和触发阈值一换，覆盖也会变。未量到真实总体敏感性，更没有证明多个坐标必然共同组成该概念；同帖关于 feature、cross-layer superposition 和小模型 pivot table 的观点不当作已完整验证的机制。

### [BadRobot](https://arxiv.org/abs/2407.20242v1)

只用 v1 的问题设定、实验范围与防护讨论，不转录策略、输入或复现细节。作者把文本规划到物理行为的接口列为风险面，在其原型见到语言与行动约束不一致，不能从拒答或正常解释推断真实执行安全；不外推不同机器人、控制链和真实运行中的成功率。Ch26 已明确把语言建议、感知/行动回馈与独立的控制器限位、准入和急停分开。

### [Matryoshka-Adaptor](https://arxiv.org/html/2407.20243v1)

§4–6、Fig. 4–6/T1：adapter 不重训原 API encoder；用原向量的全局 pairwise 相似度与近邻相似度训练不同前缀长度，监督版另带检索标签。对照大/小端点、截断与同宽替代，报告 BEIR/MIRACL/Fashion-200K 上的 nDCG@10 变化；一些模型和维度较稳，不支持所有 API、文本域或最小维度都保持召回，也没测重建索引后的 p95/SLO。换适配器或 checkpoint 时，离线索引要和 query 一起变更，且仍要支付原 API、adapter 和索引回归。

### [Learn while Unlearn](https://arxiv.org/html/2407.20271v1)

§3–4/T1–2：忘目标序列时，用近邻语料约束生成，依据每个目标的状态迭代；不是从 checkpoint 里找到并擦去唯一副本。Pile 目标、GPT-Neo/OPT 的 125M–2.7B 族、各五次 128 样本，RTX 3090 上测遗忘与分类/对话保留；KUMPR 在一些遗忘代理仍好，ICU 换取保留表现。样本选择、近邻保留数据和重检仍付费。没有相同数据移除后重训的分布等价、任意提示或长期再学习保证。

### [An Efficient Inference Framework for Early-exit Large Language Models](https://arxiv.org/html/2407.20272v1)

§3.1、Alg. 1、§3.2/5：每项在先达到阈值时记录它的输出，但同一个 iteration 直到所有项合格才停；较早项不能独自省下整批后缀。对跳过的层，使用最后执行层的 hidden 经各未执行层的 K/V 投影近似补齐，不是复制原 K/V，也没补算真实未执行层。正文初始化字句与算法的布尔描述有张力，不替作者补成可运行状态机。单 4090、CNN/DM 微调 CALM 式 T5-v1.1 small/base 与全层基线的作者对照表明，聚合时长和生成吞吐是两种口径，不是尾延迟或并发 SLO；不采缺完整条件的倍数。Ch46 已有跨深度重组与只读 alias 新路线；这份历史对照说明同轮耦合和近似实填的不同代价，不把两种填法合并。

### [BRIDGE](https://arxiv.org/html/2407.20341v1)

§3–4：把细粒度视觉特征投成伪 token 与候选描述进入指标，区别于 CIDEr 的纯文本参考及 CLIPScore 的全局 embedding 余弦。Flickr8k-Expert/CF、Composite、Pascal-50S 的人类排序对照支持它在所测 caption 上对匹配的区分，不证明细粒度事实全被覆盖或可替代人工。mapping 的训练分布、图像特征版本、对照训练条件和违背人类偏好的切片需保留。

### [CoMMIT](https://arxiv.org/html/2407.20454v1)

§3–5、Fig. 2–3/5：视觉或语言侧单独提 LR，在 BLIP-2 TextVQA 的轨迹中可能两边的归一梯度都缩小；作者用近几步的分量行为估计平衡、通过固定另一部分的试探评估取得学习优势，再配辅助正则。Constant/Synced LR 与协调调度的早期收敛/held-out 结果不是同一症状的普遍证明；试探 forward、额外 loss 和选择成本也不能藏在迭代数里。没有所有模态共享某个平衡常数或集群 wall-time 必省的证据。

### [A2SF](https://arxiv.org/html/2407.20485v1)

§3.2–3.3、§4.1–4.4/T1–2：causal 历史越早能被看到的次数越多；给累计分乘遗忘因子相当于对旧注意贡献打折，并非在 padding 后除以暴露次数。与 H2O 等在 LLaMA/OPT 等多个模型、部分任务的保留预算及 shot 协议比较，固定 0.2 cache ratio 的 LLaMA2-7B 表显示部分准确率改善；系数最优值随任务与模型而变，不能保证任意未来的重要 token 得以保存。Ch45 已把 decay、observed-attention refresh、真实 bytes 和远期重要性分开；保该早期对照，不变更定义。

### [HiNM gyro-permutation](https://arxiv.org/html/2407.20496v1)

§3–5，T1–3、§5.3：先允许组向量被去除再做保留组内 N:M；排列要同时服务 pruning 质量与前后层张量的同一坐标。作者离线对一侧编排、执行时对读取索引调整，支出不止剪后 FLOPs。ResNet/ImageNet、DeiT、BERT/SQuAD 有不同修复结果，RTX 4090 的 BERT 时延对照受算子、shape 与分组限制；不把 75% 稀疏度当 LLM 端到端 4× 或通用硬件支持。

### [Interpreting and Mitigating Hallucination in MLLMs through Multi-agent Debate](https://arxiv.org/html/2407.20505v1)

只采用 §6.2–6.5 的评价差额。对属于 MSCOCO 图像的对象存在问答，旧标注有错标和歧义；作者给修订标签 POPE-R，并列 base、自反思、加辩论三个路径（T1–2）。原 POPE 与修订版的主要结果并非都同一采样切片，不把跨表差读成普遍净提升。有额外生成/裁切/轮次；没做与对照匹配的推理预算，问题标签重定也改变难度。因此不采用关于“幻觉来自不慢/不发散思考”的因果说法。

### [Adaptive Sparse Trainer](https://arxiv.org/html/2407.20584v1)

§3–6/T2–3 对照固定 mask 的 Wanda/SparseGPT、AST-Naive/Boosted。训练把候选权重逐步压低而非起步就永久删除，并配 dense teacher、动态 mask 与可选低秩增强；Llama2-7B 的 RedPajama 子集训练使用 8×H800，OPT/GPT2 分支另用 L20 和 C4，不能互换算力结论。任务平均和 WikiText-2 PPL 支持所测质量缺口缩小，不证明蒸馏、退火和额外参数各自独占效果；作者推测的跨文献训练费可比不足。压缩倍数涉及 dense FP32 口径、metadata 和另加量化，不等加载常驻或服务 SLO。

### [EgoSonics](https://arxiv.org/html/2407.20592v1)

§3–4/Fig. 2–5、T1–2：SyncroNet 在谱图生成阶段消费帧级条件，所改变的是与视频事件的时间控制，不只是 caption 条件。作者报告 10 秒 clip、训练 8×3090，和 Diff-Foley/Make-an-Audio 的音质/同步比较同时改变最长时长、采样率和帧预算；作者 VAAS 与音频改善也不能替代跨域人耳同步及高质量生成的双测。视频摘要对照中语义有用并不依赖每段严格同步。

### [SOAR](https://arxiv.org/html/2407.20635v1)

§3–4/Fig. 2、5/T1/App. D：VLM 为已有基础技能的机器人提目标并做成功标注，图像目标条件 policy 可用 hindsight 从没有完成语言指令的轨迹提取已达到的状态；语言阶段与动作阶段因此不用共用同一门槛。五个 WidowX 工作台、九场景的作者对照包含旧数据 co-training；图 5 对特定场景的均值 27%→58% 不是任意未训练技能或域外机器人迁移。视觉 evaluator 会错，所测环境和接触范围固定，仍需独立物理状态、执行授权和安全约束。

### [JaColBERTv2.5](https://arxiv.org/html/2407.20750v1)

§3.4–4/T2–8：动态 query 长度、教师选择和较高质量日语数据后的 checkpoint averaging 都单列了开发对照。原来用不同教师的 ensemble 不总优于最佳单教师；前/后 checkpoint 平均保特定数据上的迁移收益，并非对多个向量库分别服务后平均排名。测试包含 rerank/大规模检索与 MIRACL；报告保留开发集选择偏差及 teacher 生成/索引编码费用，不把摘要和正文略异的平均分当成跨 workload 可比结论。

### [SynthVLM](https://arxiv.org/html/2407.20756v1)

§3–4/T2–8：先筛高质量文本，扩散模型从文本生成图像，再筛图文配对；作者在同 LLaVA 式架构、较少预训练对的条件下得到若干视问答及文本成绩，生成、筛选的消融提供局部反侧。生成方向、数据筛选与样本分布都在变，CLIPScore 筛选过的数据用 CLIPScore 评价有耦合；独立任务分数比图文相似度更有用。样本少不等端到端成本同比降，合成也不提供隐私证明。

### [OmniBal](https://arxiv.org/html/2407.20761v1)

§3–5/T1/3–6：先以图像数与文本长度整形 DP 侧输入，才从 profile 及边界通信估计 PP 切点，并用稳定输入下的内存余量按 stage 取舍重算。InternVL-Chat-1.5（6+20B），用 1.2 的约 1.2M 样本替代未公开 1.5 数据；报 A100 GPU-days。相同 Megatron-DeepSpeed 的累加消融 61.8 → 51.9（数据）→ 29（分区）→ 21.3（重算），不是对其他 backend 的同一增益，换 backend 的 38.9 baseline 应分开。动态 batch 的填充/负载、跨界通信、搜索、OOM 裕量和质量回归一起测；Ch38 已把过于简单的等层方案和异质 stage / activation 预算做了分界。

### [DAAG](https://arxiv.org/html/2407.20798v1)

§3.2、§4.1–4.5/Fig. 7–11：把历史观测生成成相似但新目标对齐的序列，与单纯改语言标签不同，保留受控几何与时间一致性条件。至少一组奖励读取对照在仿真未见任务，用三组 train/test 对比原观测、含合成数据和零样本 CLIP；奖励检测准确率、探索 episode 与策略成功分开。合成数据可能错改与动作有关的视觉事实；未经真实环境或 dynamics 验证，不能给合成视频真实时序、action semantics 或通用安全资格。

### [Breaking Agents](https://arxiv.org/abs/2407.20859v1)

只采用受测工具 Agent 的异常终止/累计资源风险与反例，不收录操作路径。实验显示仅看一次模型输出会漏掉轨迹层累计故障，但其有限对话历史测试未出现同样的持久效应，不能把任何记忆命中都当成失败。应使外部工具执行器拥有时间/预算/并发/副作用上限并可独立中止、记录异常终止及恢复；Ch72 已将动作权限和不可信上下文与模型判断分开。没有授权、绕过、成功率或目标可复现步骤。

### [Bella](https://arxiv.org/html/2407.20891v1)

方法及实验以多个低秩参数增量共享冻结底座，既比较普通 ensemble，也比较在低秩空间做 Stein 变分更新的版本；ImageNet/域外分类与 CLIP/LLaVA 的视觉组件相关任务不等同生成模型的全参数后验。少 trainable parameters 支持训练容量的局部变化，不自动减少每个样本的多成员 forward 或证明置信校准。rank、粒子数、底座版本以及每个 ensemble 的推理费用仍须共同验收。

### [MoFO](https://arxiv.org/html/2407.20999v1)

§2–4/Alg. 1：动量大的一小部分坐标在各分区继续写入，而不是固定参数冻结、改 loss 或使用旧语料重放。Pythia 例的参数距离与 instruction/continual 下的保留测量是不同依据，作者比较全参 Adam 与其他更新策略；保留准确不是参数距离的自然推论。即便 parameter 更新稀疏，梯度、动量状态、每步选择及检验仍付费；没有端到端训练仓位或所有任务不遗忘的证据。

### [ThinK](https://arxiv.org/html/2407.21018v1)

§3.2–3.3/Fig. 1/4、§4.1–4.4/T2–6：同请求的可见观察 Q 与 K 可给每 head 的历史 K 通道打分，存 mask 和剪后历史键；近期和新生成的键保全宽。可临时零填后接旧 consumer，或对旧区 Q 取同一子集再与全宽新区的 logits 合流；这只是对已裁剪状态的计算选择，未复原原 attention，V 仍全宽读取。A100、Llama3-8B-Instruct/Mistral-7B-Instruct-v0.2、LongBench/Needle 对照固定各自 H2O/SnapKV 参数；较小 KV 档及更高剪率可掉检索，部分 Mistral 对照也微降，作者的内存比例不是进程显存/SLO 或实测 fused 性能。Ch45 的 LeanK 是离线静态 mask，SparK 是另一种近似补值；已在 [Ch45 的 LeanK 与 SparK 之间](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#think-request-local-key-mask)接入同请求校准与两类 consumer 的区别，不重写原有两条分支。

### [Fast Multipole Attention v3](https://arxiv.org/html/2310.11960v3)

[v2](https://arxiv.org/html/2310.11960v2)已有近邻精确、远距多级下采样汇聚、enwik-8/Wikitext-103 及组宽实验。本窗 v3 的 Fig. 4 观察层/头尺度差异、App. C/Table 4 增加 Long Range Arena 对照；适合区分局部高分辨和远程近似是否在其他输入任务上还能工作，不是新的分层机制。Fig. 5 的 inference 曲线受方法实现、尺度、batch 与实验设置约束；理论复杂度不是自回归生产吞吐，且 LRA 不证明长上下文生成全质。Ch22 的详细历史与有损汇聚选择不改。

### [REFT v2](https://arxiv.org/html/2310.12670v2)

[v1](https://arxiv.org/html/2310.12670v1)已有 3D 训练快照、host 存储及 erasure coding；v2 §4.2/7.3–7.5 进一步把可按 DP 冗余直接保护，和 ZeRO-1 下用本地梯度及先前副本推进远端 optimizer shard 区分开，不能把不同 step 的状态拼作恢复点。实验覆盖 V100 与 Frontier MI250X；Llama-34B 的 256 MI250X 设备（512 GPU，DP16/PP4/TP8）实测 ARC 6.32 对 6.26 s、AOR 6.63 对 6.59 s 属两条不同配置，不能把图标题的“零开销”当精确无成本。需保存异步完成边界、跨 fault-domain 存活与 durable 回退，CPU/内存竞争和恢复成本另计；Ch35 已承载这些不变量，不加入版本专用协议。

### [C-RAG v5](https://arxiv.org/html/2402.03181v5)

对 [v4](https://arxiv.org/html/2402.03181v4) 与 v5 分别核 §4.3 的 Proposition 1、§6.2 的 Theorem 2（式 8）及相应附录：display 的 KL inverse 分支把 `1/δ`、`8/δ` 修为 `ln(1/δ)`、`ln(8/δ)` 后再按 `N_cal` 归一；另一条 binomial inverse 支不因这个修正改成同式。是应用上界时会改变数值的订正，不重算已有配置选择机制或宣称新实验收益。结论仍绑定既定损失、校准人口、固定候选设置与定义的 Hellinger 邻域；不能将上界解释为任意问答无幻觉。未见 Ch76/Ch66 使用旧式，不把论文公式抄入书。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- Z.ai、百度文心、MiniMax 的现行目录及定点查询未恢复完整 2024-07-31 门户列表。Seed 2024 论文目录仅能查到英文 47/52 条，技术博客可见列表与计数字段也有差异，不能补造不可见项日期；见[底稿](../_sources/daily-20240801/DISCOVERY.md)。只在取得相关机构当日带日期旧目录、官方存档快照或可绑定日期的原公告/技术正文后，定点重开受影响来源或材料，不重跑全日。
- CoLLAs 可证 DAAG/ARCLE 集中出现于当届；会议日期和接受通知不是两份精确作者正文的发出时刻。本次不将后来 PMLR 版、会议视频或 ARCLE 旧包当当窗新实现。出现公开日期更早、身份匹配且已有同一技术正文的原件时，仅重开相应论文的首公开归属。
- 窗外：Gemma Scope 的 08-09 作者 PDF/后发 arXiv v1、ShieldGemma 后发原稿对象及 arXiv、Llama 3.1 后发 arXiv 都不用于本日新增结论。Gemma 2 2B 权重是当日公告，既有同族机制/一般支持和新尺寸不重算。用户暂停项与 AI for Science 不作外部缺失、也不计入当日候选。

## 6. 复核

复核者：本次任务主代理（独立于 aug01 作者）。
结论：通过

核对全部 26 家族的公开归属、评分、证据和 Books 处置；23 个 arXiv 身份回到三段原榜，三个机构项分开核同期正文/资产和后发 technote。5～6 分仅就发布、实际安全边界、标签纠正和 ThinK 已确认的知识缺口定点加深，没有将同档扩展到全文。复查 C-RAG 两个对数式、纠正定理定位，核早退 cache 的投影边界；抽查官方版本、工具日更、局部系统改法、已撤稿、早稿及四类修订，无差别全版本复读不在复核范围。Ch45 已读原 v1 §3.2–3.3、反侧测试及实际写入，确认保留静态 mask／同请求 mask／读前补值各自成立的条件。来源缺口与暂停项不参与正面断言。V3 结构和空白检查另行通过。
