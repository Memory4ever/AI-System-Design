# Daily Research — 2024-09-18

**规范：** V3
**窗口：** 2024-09-17 ～ 2024-09-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:12:06+08:00

## 1. 结论

北京时间 09-17 的 arXiv 原榜有 689 New、103 Cross、471 Replacement。当前稿列 55 个家族，21 项深入、32 项标准、2 项关闭。RetrievalAttention 用 Prefill 已有查询的邻居关系建 Key 图，补入 Ch45 并通过独立写后核对。ELMS 的端侧切换和 Inf-MLLM 的压缩缓存分别改变驻留与可读历史。Seed-Music 保三类表示的具体控制差别。Qwen 72B 工件的预置不等开放，Pixtral 的新公共服务和早已公开的输入工件分账。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[Research index](https://openai.com/research/index/)、[RSS](https://openai.com/news/rss.xml)与[开发者 changelog](https://developers.openai.com/api/docs/changelog)，在当期发布线索及事项相邻日期筛选。 | 受阻 | 现有 RSS 与 API 页截于近期。9 月 o1 只确认较早正式公开，未恢复覆盖整个目标日的官方公开研究清单。见 §5。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API 日志](https://platform.claude.com/docs/en/release-notes/overview)和[最近的历史新闻目录](https://web.archive.org/web/20240916144551id_/https://www.anthropic.com/news)，检查模型、执行及新接口。 | 受阻 | 目标日前的公开目录与后继资料只给边界。缺目标日历史目录，已知较早 Workspaces 不当本日新入口。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/)、[Google Research 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)及 [Vertex AI 原日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | DeepMind 官方选编相邻为 09-07→09-19，Vertex AI 为 09-03→09-18。Google Research 年目录缺可定位到目标日的公开字段。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Blog p10](https://ai.meta.com/blog/?page=10) 和 [p11](https://ai.meta.com/blog/?page=11)、[工程 9 月目录](https://engineering.fb.com/2024/09/)。 | 受阻 | 博客历史日段支持邻接事件，FAIR 目标日逐条公开归属没有回放。只保具名事件或对应原榜材料。 |
| SRC-QWEN | [Qwen 官方 Blog](https://qwenlm.github.io/blog/qwen2-vl/)、[Qwen2-VL 历史说明](https://github.com/QwenLM/Qwen3-VL)、[HF 指令版提交记录](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)及其三个量化变体的原提交和许可。 | 已检查 | 早期 2B/7B 与 72B API 已公开。09-17 HF 文件预置无法证明已有访问，官方声明和许可均记 09-19 已提供。streaming demo 当窗 authored，具名 PR 翌日公开。仅采用准确公开日期。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)与 [V2.5 工件历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)。 | 已检查 | 按实际 V2.5 权重、接口与 tokenizer 历史直到相邻条，目标日无可定位的新工件。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[平台旧 changelog](https://platform.moonshot.cn/docs/changelog)和 [MoonshotAI](https://github.com/MoonshotAI)的相关公开入口。 | 受阻 | 早期 Kimi 工具只给月度边界，缺同一具名接口目标日的原始变更记录。 |
| SRC-TENCENT-HUNYUAN | 用户停止访问整源及已识别的同身份。 | 受阻 | 待用户明确恢复且原入口可用。 |
| SRC-ZAI | [Z.ai Research p2](https://www.zhipuai.cn/zh/research?page=2)、[版本说明](https://docs.z.ai/release-notes/new-released)及 GLM-4 / CogVideo 本窗公开 PR 归属比对。 | 受阻 | GLM-4 支持配置字段的 PR 已核。CogVideo 09-17 authored 与 09-18 公开 PR 不重合。旧研究日档未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)和 2024 目录 API 的论文／博客分页，定点 [原 cs.SD 公告](https://web.archive.org/web/20240917102717id_/https://arxiv.org/list/cs.SD/new#item2)。 | 受阻 | Seed-Music 确认目标日技术正文。官网论文分页只返回 47/52、博客 2/31，后续页曾实际请求并空，完整日段待具名原件。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)与目标日 archive closest。 | 受阻 | 可用博客历史回放最邻为 2025-06，不填入 2024 窗口。缺当期原日期页或具名实现。 |
| SRC-XIAOMI-MIMO | [官方首期技术报告](https://arxiv.org/abs/2505.07608v1)及组织历史。 | 不适用 | 来源始于 2025。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent 技术页](https://agent.minimax.io/docs/techblog)与当期相邻英中文 news API 页 8–10。 | 受阻 | 目标日期最近公开页远离窗口，只能保既有 Video-01 前期身份。真实当日目录或有证日期的具名工件到达后重开。 |
| SRC-ARXIV | [09-17 原 cs/New](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new)，核 New 689、Cross 103、Replacement 471；定点原 cs.SD，按相关分类和议题筛选。 | 已检查 | 候选以确切原榜和版本定档。停止位置与未采用的替换见附件。 |
| 表外：[Mistral 当日具名发布](https://mistral.ai/news/pixtral-12b/) | 受前日 Pixtral 工件交接触发，只读 [机制公告](https://mistral.ai/news/pixtral-12b/) 与 [9 月服务公告](https://mistral.ai/news/september-24-release/)和两家族卡。 | 已检查 | 新增服务、作者证据及 Mistral Small 的模型和许可均分角色。没有把该机构每周入口转入 Daily。 |
| 表外：[NVIDIA ADLR NVLM](https://research.nvidia.com/labs/adlr/NVLM-1/) | 由当日具名发布线索触发，只查作者页、arXiv v1 与 [HF 历史](https://huggingface.co/api/models/nvidia/NVLM-D-72B/commits/main)。 | 已检查 | 作者页日期限定为项目预告，当前下载链接与晚论文或代码不同角色。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Seed-Music 的三个表示分别服务生成与局部编辑](https://arxiv.org/html/2409.09214v1) | 2024-09-17 | 普通音乐生成选择可续写音频 token、可编辑谱面或适合时间掩码的连续 latent，改变消费者可用的控制粒度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有生成章节承载表示和条件，保作者实例的有限差异 |
| [Pixtral 12B 的正式服务与同家族证据](https://mistral.ai/news/pixtral-12b/) | 2024-09-17 | 在旧开源工件之外公开作者的逐张图像网格证据、受测对照和服务入口，改变可调用的输入与边界。重要修订，不重复评分 | 深入完成 | 仅报告：应用入口和比较规则，网格/边界沿原工件 |
| [Mistral Small 24.09 的开放模型与接口](https://mistral.ai/news/september-24-release/) | 2024-09-17 | 在 MRL 下交付同路线 22B 模型和 API，确认新卡、模型权重与接口角色。1 + 2 + 1 = 4 | 已关闭 | 仅报告：不从官方排行逆推训练变更 |
| [NVIDIA NVLM 的作者预告与模型权重角色](https://research.nvidia.com/labs/adlr/NVLM-1/) | 2024-09-17 | 作者项目页提出不同视觉融合与 tile 位置标签，说明当期问题和后继工件身份。1 + 2 + 1 = 4 | 已关闭 | 仅报告：采用题名与官方页面角色，权重和实验精版另归其日 |
| [GLM-4 微调示例提出兼容配置字段](https://github.com/zai-org/GLM-4/pull/563) | 2024-09-17 | 在纯文本 finetune dataclass 预留 freezeV，处理配置文件具有未知字段的报错。重要修订，不重复评分 | 深入完成 | 仅报告：本窗提出代码，之后才主支合入 |
| [ELMS 在同一端侧实例切换模型和提示预算](https://arxiv.org/html/2409.09071v1) | 2024-09-17 | 受 SLO 约束时按重要性重排可置换的模型单元，使子模型可增减参数块，再与可变提示配置联合选择。3 + 2 + 2 = 7 | 深入完成 | 仅报告：设备与请求分布决定是否摊销 |
| [Inf-MLLM 的有界流式 KV 读写](https://arxiv.org/html/2409.09086v1) | 2024-09-17 | 持续到达的多模态输入需要固定自注意内存，提出局部累计分数与偏置让最近提示能替换旧热点。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45 归一化与驱逐策略](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#attention-normalization-与-eviction-policy-是联合设计)，近期窗口、历史偏好和归一化会共同改变所见历史。见同章滞后评分与随 Workload 变化的保留预算。 |
| [离线语音识别中视觉提示的增益依赖噪声](https://arxiv.org/html/2409.09221v1) | 2024-09-17 | 区分同步视频口型与间接文档 OCR，对不同音频噪声档和视觉选择方法做实测。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定音画、文档和识别任务 |
| [把可见中间生成和网络内递推分开计复杂度](https://arxiv.org/html/2409.09239v1) | 2024-09-17 | 以有限精度模型和清楚任务语言分开中间输出引入的序列工作量与 hidden state 的内循环。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定形式假设与作者合成任务 |
| [训练损失和上下文复制表现的变化不同步](https://arxiv.org/html/2409.09281v1) | 2024-09-17 | 用受控合成复制任务检查训练步、数据和正则如何改变能力出现时间。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定复制探针与训练规模 |
| [开放组合的多模态存在性测量](https://arxiv.org/html/2409.09318v1) | 2024-09-17 | 通过新对象组合生成存在性对照，避免只在固定 hallucination 问题上评价。2 + 2 + 2 = 6 | 标准完成 | 仅报告：新组合不证明训练语料从未出现 |
| [用任务相关的值模型对普通工作流步骤排序](https://arxiv.org/html/2409.09345v1) | 2024-09-17 | 以搜索收集候选动作中间回报，训练独立值模型辅助有限工作流选择。2 + 2 + 2 = 6 | 标准完成 | 仅报告：值分数仍由任务奖励和观察覆盖决定 |
| [语音修复蒸馏保持词语信息](https://arxiv.org/html/2409.09357v1) | 2024-09-17 | 在受测掩码声学恢复中另给语义教师，分开看可懂度和听感。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定既定 VCTK/LibriSpeech 噪声条件 |
| [把音频字幕质量和生成多样性分开测](https://arxiv.org/html/2409.09401v1) | 2024-09-17 | 同一音频条件下以非自回归扩散生成文字，查看质量、采样和多样性取舍。2 + 2 + 1 = 5 | 标准完成 | 仅报告：限定字幕模型、评估协议与单次测量 |
| [视觉防护中同时评价受保护与正常识别](https://arxiv.org/html/2409.09406v1) | 2024-09-17 | 在受测物理可见和红外条件核对局部输入恢复的防护边界及代价。2 + 2 + 2 = 6 | 深入完成 | 仅报告：仅采守方鲁棒性结论 |
| [机器人策略评价的初始条件与行为进度](https://arxiv.org/html/2409.09491v1) | 2024-09-17 | 将同起始条件下的行为失败、过程阶段和最终成功分开评分。2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通操作台架的诊断量尺 |
| [ESPnet-EZ 减少语音模型微调配置路径](https://arxiv.org/html/2409.09506v1) | 2024-09-17 | 把数据输入与训练器接口移到普通 Python 可复用结构，分别核对接入和实际模型质量。1 + 2 + 2 = 5 | 标准完成 | 仅报告：特定工具接口和示例 |
| [少样本个性化选检索还是适配](https://arxiv.org/html/2409.09510v1) | 2024-09-17 | 在按时间切分的用户资料布置上比较直接检索、单用户 PEFT 与混合。2 + 2 + 2 = 6 | 标准完成 | 仅报告：可用资料量与隐私属性分开 |
| [离线 RL 把低频计划与局部行动分开表示](https://arxiv.org/html/2409.09513v1) | 2024-09-17 | 先产生多个计划 token，引导同一训练轨迹上的短步动作生成。2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开离线仿真任务与计划预算 |
| [文本引导两路消费视觉特征](https://arxiv.org/html/2409.09564v1) | 2024-09-17 | 按用户问题重加权低成本视觉特征并用少量潜 token 访问补充细节。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限原视觉输入与对照模型 |
| [噪声鲁棒视觉语言桥接训练](https://arxiv.org/html/2409.09582v1) | 2024-09-17 | 保冻结视觉和语言端，把噪声图文配对的桥接训练、负例和少样本迁移分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用普通视觉 benchmark |
| [大运动插帧先作局部对应再作生成](https://arxiv.org/html/2409.09605v1) | 2024-09-17 | 用 diffusion feature 提运动和局部融合，另保参考帧约束以减小遮挡补全与视觉一致冲突。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只限两输入帧和作者大运动样本 |
| [对话状态跟踪分别估计单项与总体信心](https://arxiv.org/html/2409.09629v1) | 2024-09-17 | 把生成的槽位状态与正确性置信分开，比较可访问 logits 和黑盒路径。2 + 2 + 2 = 6 | 标准完成 | 仅报告：MultiWOZ 的 JGA 与校准口径 |
| [SparX 在层级视觉模型选择稀疏跨层路由](https://arxiv.org/html/2409.09649v1) | 2024-09-17 | 让有限前层特征参与异构层级读出，并比较吞吐和内存的代价。2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者视觉 Mamba/Swin 实例 |
| [CAT 按设备流水计划组织 Transformer 计算](https://arxiv.org/html/2409.09689v1) | 2024-09-17 | 把 Transformer 算子映射到 Versal AI Engine/可编程逻辑，比较融合和不规则搬运的类型。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 Versal 配置与对照 |
| [ELSA 为不同 ViT 层搜索半结构稀疏率](https://arxiv.org/html/2409.09708v1) | 2024-09-17 | 层内质量和加速器形状的反馈共同决定 N:M，不按参数量统一剪枝。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定实际稀疏 kernel 与 ViT 条件 |
| [CLIP 对相对类别信息的文本监督](https://arxiv.org/html/2409.09721v1) | 2024-09-17 | 用描述类别差异的对照来训练联合空间，比较差分读出和普通检索分类。2 + 2 + 2 = 6 | 标准完成 | 仅报告：文本合成与类别对照的人口限制 |
| [随机二次优化中动量何时有阶数优势](https://arxiv.org/html/2409.09745v1) | 2024-09-17 | 在有限谱衰减和噪声模型的二次问题中界定 SGD 与加速 SGD 的学习难度区间。2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论前提和数值实验均限定二次族 |
| [用图内参考物做定量空间判断](https://arxiv.org/html/2409.09788v1) | 2024-09-17 | 在需要绝对尺度时引入图中参照，比较提示方式和可判定阈值。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定普通空间问题和测量容差 |
| [把向量量化从单量化档扩展到多位](https://arxiv.org/html/2409.09913v1) | 2024-09-17 | 针对 ANN 距离估计在比特预算扩大时控制误差与编码成本，明确高维分析的假设。2 + 2 + 2 = 6 | 标准完成 | 仅报告：距离估计和向量索引边界 |
| [SFR-RAG 在证据缺失和变动时的回答行为](https://arxiv.org/html/2409.09916v1) | 2024-09-17 | 给检索后的模型补上下文充分性和反事实对照，不只增同一 QA 排名。2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开上下文评价和所测模板 |
| [已知污染注入揭示检测度量分歧](https://arxiv.org/html/2409.09927v1) | 2024-09-17 | 对五种信号用受控注入检验并比较已有模型结论的一致性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 oracle 与实际未知训练语料分开 |
| [提示优化用的答对不确定性与答案变化分开](https://arxiv.org/html/2409.10044v1) | 2024-09-17 | 在固定题与候选提示间对比正确性相关和输出变化相关的多种估计。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测合成和公开数学人口 |
| [知识编辑推断输出改结构后替换关系](https://arxiv.org/html/2409.10132v1) | 2024-09-17 | 先收受约束的事实三元组，在输入上下文中替换再进行多跳问答。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定抽取、实体和已测知识编辑任务 |
| [一个 embedding 主干分别适配检索两端和其他任务](https://arxiv.org/html/2409.10173v1) | 2024-09-17 | 以共用主干、任务 LoRA 与可截短维度拆开任务、向量身份和索引预算。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76 编码容量与读出](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收)，查询/文档编码身份与维度进入索引协议。 |
| [FitPrune 以注意力变化确定视觉 token 层配额](https://arxiv.org/html/2409.10197v1) | 2024-09-17 | 少量标定样本为各层生成静态裁剪配额，运行时仍按当次注意取得索引。2 + 2 + 2 = 6 | 标准完成 | 仅报告：匹配的模型、标定数据与 FLOPs 预算 |
| [Cognitive Kernel 分开状态读出、记忆和普通任务执行](https://arxiv.org/html/2409.10277v1) | 2024-09-17 | 公开系统分离局部感知与持久记忆读写，在有限普通工作流中检验状态获取的证据角色。2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开公式/文档等良性任务，执行权限单独核 |
| [视觉语言模型对对象状态与属性绑定的局部失效](https://arxiv.org/html/2409.10488v1) | 2024-09-17 | 分开问对象和问状态，再用两对象反例检查文字与图像是否真实对齐。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只保作者评价的视觉状态诊断 |
| [用合成谜题分开搜索顺序与填格准确](https://arxiv.org/html/2409.10502v1) | 2024-09-17 | 更换训练序列次序和可见解题过程，并分别测单格、整题及可探针恢复的候选集合。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 Sudoku/Zebra 合成任务 |
| [RetrievalAttention 将 Prefill 查询的邻接投影到 Key 图](https://arxiv.org/html/2409.10516v1) | 2024-09-17 | 以 Prefill Q 的精确 top-K 邻接构造持久 K 图，再在 CPU/GPU 分担动态和常驻 KV 的有限选集读出。3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#将-query-检索成本提前支付到-prefill) 的 Prefill 近邻索引分支，已实际写入。 |
| [DoReMi 新增普通真机上判断动作失配的受限对照](https://arxiv.org/html/2307.00329v4) | 2024-09-17 | 在已有逐步执行监控上增加人形台架取放与堆叠受扰测试，使监控和复规划的作用更可比较。重要修订，不重复评分 | 深入完成 | 仅报告：受测低层控制器与普通操作 |
| [MLLM-Bench 补逐样本评委的长度偏好及粒度](https://arxiv.org/html/2311.13951v3) | 2024-09-17 | 把既有逐项标准的人工一致率与同族输出长度偏差、能力分组进一步区分。重要修订，不重复评分 | 深入完成 | 仅报告：测量者、锚模型和受测视觉任务 |
| [DDPM 的 Wasserstein 界补数值示例](https://arxiv.org/html/2312.05989v2) | 2024-09-17 | 将已有理论的有限矩条件和经验采样的适用边界更易校验。重要修订，不重复评分 | 深入完成 | 仅报告：使用附录合成例与原定理 |
| [秩校准新增语言模型参数对照](https://arxiv.org/html/2404.03163v2) | 2024-09-17 | 增加多配置重采样和标签样本量对照，校验相对排序的稳定性。重要修订，不重复评分 | 深入完成 | 仅报告：绑定给定回答正确性函数 |
| [Mallows-DPO 对偏好离散度估计补可控和跨域检查](https://arxiv.org/html/2405.14953v2) | 2024-09-17 | 保持已有离散度模型，新增已知 Mallows 分布的恢复检查及具体调参对照。重要修订，不重复评分 | 深入完成 | 仅报告：真实人偏好不由模拟数据识别 |
| [Quest 的长文本合成加入超长位置敏感度例](https://arxiv.org/html/2405.19846v3) | 2024-09-17 | 在原查询驱动合成不变时，补超过此前长度下合成随机数字针的对照。重要修订，不重复评分 | 深入完成 | 仅报告：合成 needle 的迁移边界 |
| [SlowFast-LLaVA 补均匀采样漏事件的反例](https://arxiv.org/html/2407.15841v2) | 2024-09-17 | 把旧的快粗/慢细分支上新增对时间定位的可读失败。重要修订，不重复评分 | 深入完成 | 仅报告：不将定性反例当线上错误率 |
| [注意力拓扑置信度补防御性文本检测对照](https://arxiv.org/pdf/2308.11295v2) | 2024-09-17 | 在前三种语法可接受测试之外新增防御性文本检测切片和 MSD 基线，分开看辅助特征收益。重要修订，不重复评分 | 深入完成 | 仅报告：受测 BERT/RuBERT 和分类拒绝曲线 |
| [HaluEval-Wild 补人工与模型评委的分歧](https://arxiv.org/html/2403.04307v3) | 2024-09-17 | 既有开放问答幻觉任务增加困难查询分类与人工判分的一致性记录。重要修订，不重复评分 | 深入完成 | 仅报告：模型评委的人口与任务范围 |
| [概念深度的探针新增整模任务难度对照](https://arxiv.org/pdf/2404.07066v3) | 2024-09-17 | 用同测试任务的整模 Yes/No 输出对层内线性探针另设参考。重要修订，不重复评分 | 深入完成 | 仅报告：固定模型与二分类，线性可解码不等因果 |
| [实体级遗忘评价分开探针覆盖和效用](https://arxiv.org/html/2406.15796v2) | 2024-09-17 | 在旧同一实体家族的干预上新增探针集合大小与保持集的量尺。重要修订，不重复评分 | 深入完成 | 仅报告：仅采用普通合成语料覆盖和受测效用 |
| [LAMBDA 补已有数据工具的知识检索对照](https://arxiv.org/html/2407.17535v2) | 2024-09-17 | 在代码生成/执行之外分开给定程序块、选择证据与最后数值。重要修订，不重复评分 | 深入完成 | 仅报告：公开普通分析任务的回放评估 |
| [StateFlow 补不同模型的普通家居仿真对照](https://arxiv.org/html/2403.11322v5) | 2024-09-17 | 在已有状态／转移的流程上增加开源底座的同任务成本与成功比较。重要修订，不重复评分 | 深入完成 | 仅报告：只采用普通 ALFWorld 任务与有限重复 |
| [EasyControl 补稀疏输入控制的不同客观量尺](https://arxiv.org/pdf/2408.13005v2) | 2024-09-17 | 在旧条件 adapter 上增加短子集像素质量和更完整的草图到视频对照，辨输入条件与视觉取舍。重要修订，不重复评分 | 深入完成 | 仅报告：仅采用受测普通视频指标 |
| [防御性拒绝评估补忘记集和保留集的配比](https://arxiv.org/html/2407.10058v2) | 2024-09-17 | 在相同防御目标和原人口基础上检查留存效用随实验配比的变化，避免把单一配置作为结论。重要修订，不重复评分 | 深入完成 | 仅报告：仅采用防御性的汇总量尺，不传递实体数据或操作内容 |

## 4. 证据与知识整合

### [Seed-Music 的三个表示分别服务生成与局部编辑](https://arxiv.org/html/2409.09214v1)

[Tuesday 原 cs.SD New #2](https://web.archive.org/web/20240917102717id_/https://arxiv.org/list/cs.SD/new#item2)和 arxiv.content DOI 登记的 09-17T03:02:51Z 约束技术正文在本窗公开。§§3.1–3.3 Figs.1–4/Table 1 把 audio token 的自回归和 renderer、符号谱面接口以及时间对齐的连续 latent 条件分开。§4.1–4.3 的作者普通音乐样例支持各路径可提供的控制粒度，未给同一输出、预算或匿名听评的完整隔离；只采用常规音乐生成和编辑。

### [Pixtral 12B 的正式服务与同家族证据](https://mistral.ai/news/pixtral-12b/)

[作者机制说明](https://mistral.ai/news/pixtral-12b/) 的 datePublished 是 09-17T02:00Z，[作者服务公告](https://mistral.ai/news/september-24-release/) 03:00Z。PyPI 1.4.0 和旧日逐图网格、行结束/图结束编码均已有，本日不重计。原公告保 16×16 patch、行边界编码和实际 API pixtral-12b-2409／Le Chat；原评测是作者统一 harness 的各模型相对比较，prompt 针对若干模型校过，不能拆出网格、预训练数据或编码器的独立因果，更不能从 128k 名义窗口推任意图像可完整装入。较后 HF benchmark commit 16:41Z 与技术报告另归真实角色。

### [Mistral Small 24.09 的开放模型与接口](https://mistral.ai/news/september-24-release/)

[09-17 服务公告](https://mistral.ai/news/september-24-release/) 同时给 API 与 MRL 自部署条件，精确 [15:08:09Z card](https://huggingface.co/mistralai/Mistral-Small-Instruct-2409/blob/74821a5c/README.md)与其同一 revision 树可见 tokenizer 与权重；后来的 Transformers 包装提交 17:10Z 越界。缺训练或质量控制的实质设计公开，定点闭该版本。

### [NVIDIA NVLM 的作者预告与模型权重角色](https://research.nvidia.com/labs/adlr/NVLM-1/)

作者页 article:published_time 为 09-17T00:00:00-07:00。现页已链接较后 arXiv 与训练代码，不能用来认证当时所有链接、权重或表值已经可得。精确 [arXiv v1](https://arxiv.org/abs/2409.11402v1) 首提交 09-17T17:59:06Z，晚于本窗；HF 首个可定位权重快照另到 09-30 UTC。当前正件只用于有限预告及 tile 位置需可回读的接口，不给排行榜、对照因果或模型训练。

### [GLM-4 微调示例提出兼容配置字段](https://github.com/zai-org/GLM-4/pull/563)

[公开 PR #563](https://api.github.com/repos/zai-org/GLM-4/pulls/563) 于 09-17T01:52:37Z 开，10-16 才合并。[f6ee34eb exact patch](https://github.com/zai-org/GLM-4/commit/f6ee34eb.patch)只添加 dataclass 字段。纯文本训练链没有新增视觉模块冻结或 checkpoint 能力。证据支持配置兼容提案，未据此认定当时 stable release 生效。

### [ELMS 在同一端侧实例切换模型和提示预算](https://arxiv.org/html/2409.09071v1)

[目标榜 New #19](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item19)。§§3.2–3.3 分开模型参数布局与 prompt 选择，保留对更敏感的 anchor 层。§5 Tables 2–3、Figures 14–17 将真实端侧设备与构造的任务到达和 SLO trace 区分，Figure 16 固定 Redmi K60 Champion、LLaMA-7B 和 α=0，§5.3 的固定 SLO 质量对照用云端执行加手机统计；同固定端侧实例的切换成本不等冷启动、重载整个权重或所有手机服务的净收益。打包、离线 profile 和缩减后的任务质量均计入选择。

### [Inf-MLLM 的有界流式 KV 读写](https://arxiv.org/html/2409.09086v1)

[目标榜 New #31](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item31)。§§3.1–3.4 Fig.3–4 在新提示时计算 retrieval window 的状态，累加短检索窗中各新 token 对候选位置的注意力分数，据此选择旧 KV；识别保留项时的注意力偏置促使新上下文逐步进入缓存。§4.2 Table 2 与 §4.3 Tables 1/3 分开短窗检索与 2K KV 的多轮视频测试，强制淘汰并不能恢复未保留的长距事件，原 token 流很长与答全程题是不同验证。Orin 例子只核作者原型路径。

### [离线语音识别中视觉提示的增益依赖噪声](https://arxiv.org/html/2409.09221v1)

[目标榜 New #84](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item84)。§II/Fig.1 把音频、OCR／图像和同步唇读观察变为各自 token；§III–IV Tables I–II 并列含视觉和无视觉的识别错误。中等级噪声下非同步辅助更明显，过低或过高噪声与不同文字过滤设置会改变收益。只讨论公开常规语音与 OCR，不从 WER 认证事实、交互延迟或图像泛化。

### [把可见中间生成和网络内递推分开计复杂度](https://arxiv.org/html/2409.09239v1)

[目标榜 New #89](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item89)。§§2–3/Table 1 先固定有限精度、允许的 CoT 计算步和理想化识别任务，再比较堆叠和复用状态；§4 Table 2 的模型/任务边界补实证。序列输出能做外部 scratchpad，会消耗步骤和 token；其存在不证明训练必能学会推理或任意 SSM 同类。

### [训练损失和上下文复制表现的变化不同步](https://arxiv.org/html/2409.09281v1)

[目标榜 New #116](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item116)。§§2–4 Figures 2–4 把实际预训练损失、随机记号的复制能力与 batch 干预分开。只支持已测复制诊断中较晚变化，与通用语义回忆、问答和生产模型的 phase transition 各自需要验证。

### [开放组合的多模态存在性测量](https://arxiv.org/html/2409.09318v1)

[目标榜 New #140](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item140)。§§III–IV Figure 2 与 Tables I–III 把组合规则、存在性题和不同读出协议分开。新题中错误更多也可能因为共现少或场景难，不能归因于污染排除；只采用作者受测概念、场景和判分人口。

### [用任务相关的值模型对普通工作流步骤排序](https://arxiv.org/html/2409.09345v1)

[目标榜 New #154](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item154)。§§3–4 Figures 1/3、Tables 2–4 比较固定策略下增值模型的普通商品沙盒和知识问答；离线搜索价值标签受搜索成本和终局 reward 约束，在线仍依赖有效动作生成及环境返回。结论不授权访问外部账户和真实交易。

### [语音修复蒸馏保持词语信息](https://arxiv.org/html/2409.09357v1)

[目标榜 New #162](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item162)。§§II–III Fig.1、Tables I–III 对固定恢复架构增加语义损失，报告 WER、主观分数和宽带降噪分别变化。语义教师、数据及语言条件参与，不将可能较好 WER 当无偏转写或修复后身份事实。

### [把音频字幕质量和生成多样性分开测](https://arxiv.org/html/2409.09401v1)

[目标榜 New #177](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item177)。§§II–III Fig.1/Tables I–II 将声学编码与扩散字幕模型分开，质量、生成时间与多样性有独立口径。迭代步数和模型预算影响性能，字幕相似指标及词汇统计不足以判完整事实忠实。

### [视觉防护中同时评价受保护与正常识别](https://arxiv.org/html/2409.09406v1)

[目标榜 New #179](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item179)。§§III–IV Tables I–III 以受控基础分类器分离定位和恢复模块，实物回放及数字条件各自看。结果只支持有限防护设置和受测模型，无攻击复现、鲁棒性保证或未通过的真实环境迁移结论。

### [机器人策略评价的初始条件与行为进度](https://arxiv.org/html/2409.09491v1)

[目标榜 New #217](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item217)。§§2–4 Tables 1–2 比较固定初始条件、过程标注和终值；不同策略相近成功率仍可有就地失败与中间状态差别。有限次数、试次相关和评分规则约束置信度，不把一次表现当通用操作可靠性。

### [ESPnet-EZ 减少语音模型微调配置路径](https://arxiv.org/html/2409.09506v1)

[目标榜 New #225](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item225)。§§2–4 Figures 1–3 比较 OWSM 接入代码与依赖，§5 Tables 1–4 观察同工具在 ASR／翻译／意图／TTS 的实例。少写脚本不等收敛、运行和维护成本同比，也不是任意数据配置下质量相等。

### [少样本个性化选检索还是适配](https://arxiv.org/html/2409.09510v1)

[目标榜 New #227](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item227)。§§3–4 Table 1/Fig.1 在 LaMP 的已测任务上展示资料条目数与性能表现的关系。单用户 adapter、直接取历史与混合的训练和读取成本不同，相关性不隔离资料质量，数据本地化不构成隐私证明。

### [离线 RL 把低频计划与局部行动分开表示](https://arxiv.org/html/2409.09513v1)

[目标榜 New #229](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item229)。§3/Figs.1–2 的头预测计划与下游动作不在同一时间步决定，§4 Tables 1–2 用 D4RL 任务与计划参数消融比较。离线数据覆盖及仿真评价限制结果；计划可视化不证明单次决策忠实可解释或真实系统可执行。

### [文本引导两路消费视觉特征](https://arxiv.org/html/2409.09564v1)

[目标榜 New #249](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item249)。§方法 Figs.2–4 与 Table 4 区分文本引导 mask、detail perceiver 及额外 visual token。受测 VQA 结果随 token 预算变化；遗漏区域、继续读取及反事实视觉依赖没有统一证明。

### [噪声鲁棒视觉语言桥接训练](https://arxiv.org/html/2409.09582v1)

[目标榜 New #257](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item257)。§§III–IV 与 Tables I–III 的 caption、Flickr30K 双向检索和 VQAv2 绑定冻结骨干、训练样本与预处理。可比较受测连接器和数据训练协议，不能把不同人口的指标拼成少数据必胜或真实噪声认证。

### [大运动插帧先作局部对应再作生成](https://arxiv.org/html/2409.09605v1)

[目标榜 New #273](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item273)。§3.2–3.4 Figs.2–4 将对应、latent 初始化和参考注意力分开，§4 Tables 1–3 分开插帧指标、用户偏好与组件。生成能补不可见内容，但不提供其物理真值；评价依运动分布、生成预算和比较设置。

### [对话状态跟踪分别估计单项与总体信心](https://arxiv.org/html/2409.09629v1)

[目标榜 New #290](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item290)。§§3.2、4–5 Tables 2–3 与后续置信对比把模型生成质量和信心打分分开。可访问 logits、监督微调和不同 prompting 成本不可互换。AUC/JGA 尚不能替代阈值风险或线上噪声任务。

### [SparX 在层级视觉模型选择稀疏跨层路由](https://arxiv.org/html/2409.09649v1)

[目标榜 New #300](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item300)。§3 Figure 2–3 按阶段选稀疏前层集合并动态混合，§4 Tables 2–4、消融比较训练／模型规模与运行资源。ImageNet、COCO 与分割条件不同，跨层特征收益依路由形状和激活成本，不由精度证明任意语言骨干可用。

### [CAT 按设备流水计划组织 Transformer 计算](https://arxiv.org/html/2409.09689v1)

[目标榜 New #319](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item319)。§II–IV Figs.2–3/Tables I–III 将平台算子放置和软件设计空间区分。A10G、FPGA 和另一 Versal 方案的模块和目标条件不同；比较只用于该设备上并行数据流可行性，不把作者最高倍率当等预算加速。

### [ELSA 为不同 ViT 层搜索半结构稀疏率](https://arxiv.org/html/2409.09708v1)

[目标榜 New #326](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item326)。§§3.2–3.3 Figs.2–3 根据可复用 supernet 提案 Pareto 配置，再由受测质量、实现及复杂度评定。§4 Tables 1–4 覆盖 Swin/DeiT 与 ConvNeXt 约束，算量降低不直接认证真实 GPU 端到端时延，也不证明不同硬件都有对应 kernel。

### [CLIP 对相对类别信息的文本监督](https://arxiv.org/html/2409.09721v1)

[目标榜 New #333](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item333)。§§3–4 Figs.1–3、Tables 1–4 区分差分训练、分类对比提示与原 CLIP 特征。差别标签来自受控类别和描述生成；提升为观察到的识别行为，不等可解释表征的独立因果验证。

### [随机二次优化中动量何时有阶数优势](https://arxiv.org/html/2409.09745v1)

[目标榜 New #346](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item346)。§§3–4 定义谱与信号衰减、梯度噪声和上下界。§4.3–6 分开受约束的容易／较难问题与相应存在性；动量可能把困难区间的收敛率改变一个阶次，不能外推非凸深网、混精或复杂数据管线。

### [用图内参考物做定量空间判断](https://arxiv.org/html/2409.09788v1)

[目标榜 New #366](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item366)。§§3–5 Tables 1–3、空间参考提示实验按量和关系分开读，参照物先验也参与评分。指标基于相对误差容差和已配标注，改善不能认证实际深度尺度、规划约束或真实测量系统。

### [把向量量化从单量化档扩展到多位](https://arxiv.org/html/2409.09913v1)

[目标榜 New #426](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item426)。§§3.2–3.4 构造多位码、恢复距离估计并分开理论误差，§§4–5 Figures 3–4/Tables 1–3 各自对空间、编码时间和同内存召回。适用欧氏距离与旋转后的分布假设，不能把向量距离证明转为全注意力/任务正确性。

### [SFR-RAG 在证据缺失和变动时的回答行为](https://arxiv.org/html/2409.09916v1)

[目标榜 New #428](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item428)。§§2.1–2.2 Fig.2 将 Observation/生成阶段和任务训练材料分开，§3 ContextualBench Table 1 比较七个受测任务并报告证据修改和移除后的反应。外部模型比较不能独立归因于角色格式、训练或检索，可靠引用和工具权限仍要单核。

### [已知污染注入揭示检测度量分歧](https://arxiv.org/html/2409.09927v1)

[目标榜 New #433](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item433)。§§4–5 Tables 1–3 以八个任务和模型对照，区分黑盒不可取的信号、已知污染比例和弱相关。注入是作者可控的 instruction tuning 人口，不等真实预训练污染；负测度不排污染且单量尺不足以确认污染。

### [提示优化用的答对不确定性与答案变化分开](https://arxiv.org/html/2409.10044v1)

[目标榜 New #490](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item490)。§§2–5 Figures 2–4 把答案层不确定性与针对优化目标的正确性波动分开，并独立改变题和提示。受测指标往往对答案变化敏感而对正确性不敏感；不能推广为通用置信度或替代实际判分。

### [知识编辑推断输出改结构后替换关系](https://arxiv.org/html/2409.10132v1)

[目标榜 New #533](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item533)。§§3–4 Figures 1–2/Tables 1–3 对照参数改写、上下文插入和结构化读写。换的是本次依赖的知识路径，底座参数和实际事实不由此确认；不完整抽取、冲突实体与未关联的推断仍可失败。

### [一个 embedding 主干分别适配检索两端和其他任务](https://arxiv.org/html/2409.10173v1)

[目标榜 New #554](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item554)。§§3–4.3/Fig.1 明确 query/search passage 两种 adapter 及其他任务，§5 Tables 4–6 分开长度、四类失败案例与不同维度。同一主干不授换 adapter 或维度免重建；作者合成和手选失败样本的相对结果不代表任意语言/查询。

### [FitPrune 以注意力变化确定视觉 token 层配额](https://arxiv.org/html/2409.10197v1)

[目标榜 New #566](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item566)。§方法 Fig.3 同时考虑文本到图像和图像内部 attention 的分布保持，Tables 1–3/Figs.4–6 对不同固定减少目标比较模型和准确率。实际 FLOPs、读回层和壁钟开销分开，校准外域、局部细节与注意力较分散的情况仍需保护。

### [Cognitive Kernel 分开状态读出、记忆和普通任务执行](https://arxiv.org/html/2409.10277v1)

[目标榜 New #598](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item598)。§§4.1–4.3 Figures 2–3、§5 Tables 1–2 分开状态获取、长期记忆和普通工作流评价。只采用读状态/记忆的分工与可观察结果，不从沙盒成功推到实站自治、安全或越权动作。

### [视觉语言模型对对象状态与属性绑定的局部失效](https://arxiv.org/html/2409.10488v1)

[目标榜 New #676](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item676)。§§2–4 Tables 1–4 和不同负提示协议比较对象类别、物体状态和属性关系；切片中更强检测和更大模型也未保所有属性。变化不等目标身份认证、开放域状态完备或下游控制保证。

### [用合成谜题分开搜索顺序与填格准确](https://arxiv.org/html/2409.10502v1)

[目标榜 New #683](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item683)。§§3–4 Figures 3–5、Tables 2–4 比较固定/随机/求解器顺序及 beam 预算，整题正确与中间候选集探针不是同一证据。更好的序列生成可利用候选状态模式，不证明开放任务算法必然被逐步执行。

### [RetrievalAttention 将 Prefill 查询的邻接投影到 Key 图](https://arxiv.org/html/2409.10516v1)

[目标榜 New #689](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item689)。§§2.4、3.1–3.3 Figure 3 与 Appendix B.1 Eq.3–5 明确 Q→K 精确邻居用于构图，投影后删除 Q 节点；在线是近似查询。CPU/GPU 两集合分别读后按正确定标拼成所选并集的结果。§4 与 Appendix A.3 主要是预建索引后的单请求解码，RTX 4090 24GB/Intel i9 20 核及 128GB DRAM；Flat/IVF 与 RULER/∞Bench 各子任务对照有条件及质量退步。真实系统另付初建、索引及锁定 CPU 与完整历史状态；不推全部请求性能。

### [DoReMi 新增普通真机上判断动作失配的受限对照](https://arxiv.org/html/2307.00329v4)

[目标榜 Replacement #844](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item844)。从 v3 的监控、合成对照和机器人平台描述出发，v4 §IV-B、Fig.7 与 Table II 给真实人形机器人取放、堆叠的受扰见证。§V-A Table III 比较视觉检测器，§V-B Table IV 则是模型消融。云端语言和视觉检查为 1Hz，不能当低层实时安全控制或任意故障恢复。部分复杂条件需再调视觉检测器。

### [MLLM-Bench 补逐样本评委的长度偏好及粒度](https://arxiv.org/html/2311.13951v3)

[目标榜 Replacement #885](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item885)。§4 Table 6 与附录 Figure 6/Table 12 对比分别给人工/模型和长度相关结果。逐题设计评价标准及大部分主相对排序在 v2 已有；v3 扩细颗粒的诊断有助于限定作者 judge 胜率，不能把相对锚模型分数当区间概率或独立通用正确性。

### [DDPM 的 Wasserstein 界补数值示例](https://arxiv.org/html/2312.05989v2)

[目标榜 Replacement #890](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item890)。原 v1 已有以 Wasserstein 衡量目标/学得分布的界。v2 Figures 2–3 补充目标和训练模型各 2,000 点的低维示例，定理 3.1/Eq.8 新说明固定 T 下末项不随标本 n 归零，Kθ 步间乘积可缩还需逐步压缩条件。低维图有利于核对这份约束，不能推出任意图像或训练分布收敛。

### [秩校准新增语言模型参数对照](https://arxiv.org/html/2404.03163v2)

[目标榜 Replacement #968](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item968)。原 v1 已定义 rank calibration 和误差。旧变温与校准结果仍在 v2 Tables 3–4。新增部分为 §§4.2、5 Table 2 的 Llama-2-Chat 多配置重采样均值与方差，以及 Appendix F.4 Table 6 在 GPT-3.5-turbo、TriviaQA 条件下比较标签样本量，以 BERT 相似度和 RougeL 分别定义正确程度。相对排序依模型、任务与给定评价函数，分布变动、绝对风险和部署阈值仍独立验证。

### [Mallows-DPO 对偏好离散度估计补可控和跨域检查](https://arxiv.org/html/2405.14953v2)

[目标榜 Replacement #1006](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item1006)。原 v1 已有离散度估计、reward/KL 前沿。v2 Figure 1 在已知模拟离散度中比较恢复，增加 Figure 6 示例与 Table 2 不同 beta/lr 的胜率。保设计诊断，模拟可识别与真实混合偏好、评委和策略变化各自核验。

### [Quest 的长文本合成加入超长位置敏感度例](https://arxiv.org/html/2405.19846v3)

[目标榜 Replacement #1011](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item1011)。v2 已有 32k/128k 语料合成、Figure 4 与相同任务主对照。v3 Figure 5 对 500k 长输入随机数字针单独画图，不能将一次命中或只改针内容视为通用 500k 任务可靠性。组合检索、文本真实性和推理显存仍需另证。

### [SlowFast-LLaVA 补均匀采样漏事件的反例](https://arxiv.org/html/2407.15841v2)

[目标榜 Replacement #1084](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item1084)。v1 已有 fast 低空间/慢高空间的无训练数据流、Figures 2–4 和 Tables 1–7。v2 Figure 5 展示均匀采样漏掉关键瞬间和细粒度时间定位出错，限制吞吐预算下的视觉采样使用，不给所有任务的定量改善。

### [注意力拓扑置信度补防御性文本检测对照](https://arxiv.org/pdf/2308.11295v2)

[目标榜 Replacement #852](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item852)。[v1 PDF](https://arxiv.org/pdf/2308.11295v1) 已有跨头 barcode、Shapley 筛选及 En/Ita/Ru‑CoLA。v2 §§4–5/Table 3 加 ATD 和 MSD，跨头特征对 ATD 的拒绝曲线面积有受限增量。辅助读取注意力还增加推理时间；拒绝曲线不等概率校准或生成置信度；只保防御量尺。

### [HaluEval-Wild 补人工与模型评委的分歧](https://arxiv.org/html/2403.04307v3)

[目标榜 Replacement #931](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item931)。相对 v2 已有真实困难对话和生成/RAG 对比，v3 新 Tables 5–6 给查询分类 P/R/F1 及两模型回答的小型人工/模型混淆矩阵。随机 20 个问题不能认证普适评委或实际幻觉率；需要同时保参考答案、人工任务定义和条件分母。

### [概念深度的探针新增整模任务难度对照](https://arxiv.org/pdf/2404.07066v3)

[目标榜 Replacement #973](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item973)。[v2 PDF](https://arxiv.org/pdf/2404.07066v2) 已有逐层线性探针及噪声、量化。v3 新 §4.2.1/Table 2 用 LLaMA3-8B-Instruct 对九个人口定任务难度；§5.1/Fig.3 显示探针变化。这是一个基准模型的代理排序，受提示和读出位置影响，不推广到真实知识是否形成。

### [实体级遗忘评价分开探针覆盖和效用](https://arxiv.org/html/2406.15796v2)

[目标榜 Replacement #1049](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item1049)。原 v1 已有替换率、Phi-1.5 和不同起点的对照。v2 §§4–5 的 Table 2 另列探针集大小、覆盖率和取得给定探针集的平均探测轮数，配 Tables 1、4–7 及 Fig.5 区分普通合成 TOFU 的受测起点，并检查非目标实体的效用约束。行为探针压低不能认证模型已不可恢复或数据已删除。

### [LAMBDA 补已有数据工具的知识检索对照](https://arxiv.org/html/2407.17535v2)

[目标榜 Replacement #1088](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item1088)。原 v1 已有两个分析角色、知识匹配和 API 选择。v2 §实验 Tables 3–4 增与 R 或直接模型输出的定点比较及离散知识整合实例。测试任务由作者选，能交付数值不代表代码可复现、损失相同或工具可自动获得权限。

### [StateFlow 补不同模型的普通家居仿真对照](https://arxiv.org/html/2403.11322v5)

[目标榜 Replacement #945](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item945)。原 v4 已有状态组织、ALFWorld 表和 GPT-3.5 模型比较。v5 Appendix A 新 Table 10 将三类开源底座（Mistral-7B、Llama3-8B、Llama3-70B）的 StateFlow 与三代理 ALFChat 比较，Mistral 条件下双方均较弱，ALFChat 比较须同时看调用成本。单次评估只给有条件的经验信号。

### [EasyControl 补稀疏输入控制的不同客观量尺](https://arxiv.org/pdf/2408.13005v2)

[目标榜 Replacement #1130](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item1130)。[v1](https://arxiv.org/pdf/2408.13005v1) 已有条件适配、多源组合和 UCF101/MSR‑VTT 零样本主表。v2 新 Davis‑7/UCF101‑7 的 PSNR/SSIM/LPIPS 小样本表和相关报告文字，并扩写草图条件的比较。原 PDF 排版中的 Table II 标题与紧随表格人口并不匹配，按表列识别七例子集。效果依条件、生成模型及对手，不从少量前景一致性推运动正确。

### [防御性拒绝评估补忘记集和保留集的配比](https://arxiv.org/html/2407.10058v2)

[目标榜 Replacement #1072](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new#item1072)。v1 Table 2 已有固定配比下的忘记/保留两项分数与常规任务效用。v2 §5 Table 3 增 10:90 与 20:80 受控配比，作者 8B 设置和保留集采样规则固定，方法在某些切片的两项指标分离。局部拒绝与实际数据移除、开放人群泛化各自需要证据。

## 5. 缺口与下一步

[来源范围、停止位置与排除](../_sources/daily-20240918/DISCOVERY.md)记录实际入口。已列候选的原件和书稿处理见 §4。准入项目逐项完成证据审阅及 Books 处置。

**本窗终态保留项。** OpenAI 历史 Research、Anthropic 历史新闻、Google Research、FAIR、Z.ai、Seed、ERNIE 和 MiniMax 缺覆盖本日相关领域的原始日期段，Kimi 的相关 API 只有旧身份和粗粒度月份。仅在同一官方入口的当期目录、可定日的具名原文或相同工件的附时间公告获得后，重开 §2 中对应来源。混元及同身份只有用户明确允许恢复且原入口可用才重开。原有 OpenReview 验证停止保持。本窗保留项不用于正面证据、Books、无遗漏断言或性能、安全保证，材料恢复后仅定点重开 §2 对应范围。

**窗外证据。** Qwen2-VL 72B 的 HF 预置、公开 #214 streaming demo 和 09-19 许可分属不同事件。Salesforce SFR-RAG 博文 17:32Z 与 Hugging Face SQL Console 博文主支合并 16:09:25Z 均越过本窗右边界，交次日按公开角色。CogVideo X 的 09-17 作者提交只证酝酿阶段，#295 翌日公开、更晚跨日合入。NVLM 第一版论文的 09-18T00:00Z→02:10:04Z 日期界属于次日，9 月末权重再按公开角色定档。Seed-Music 机构演示页在 09-18，论文已在本日。尚未确认的正式公开角色只作对应日期线索。

## 6. 复核

复核者：/root、/root/week_acceptance（均为非作者）

结论：通过

非作者核对当期原榜两次完整回放、cs.SD 定点补检、每日源的历史边界和停止范围。全体 55 个候选按原榜精确版本或发行工件核验。抽查了已明确排除的题域、重复和版本更正，复读 Boundary Attention、InterACT 等关键排除及 Learning to Refuse 的新增防御汇总表。窗外正式发文、HF 预置、代码公开 PR 与主支合入各自保留日期角色。其余普通排除未逐项重读，不推出全库完整。

15 项重要修订均对读前后版本。修正 DoReMi 的真机和检测器证据位置、Rank Calibration 的重采样和标签量增量、Quest 的随机数字针、StateFlow 的底座和对手、TOFU 的探测轮数口径。Ch45 写前快照 `d7b17244e29bd90ce8f1a62689c006da677627d8f98934ccb29d9f24838c6ebb` 与实际写后只增一处。v1 §§3.2–3.3 和 Appendix B.1 Eq.3–5 支持两集合分别读出后的定标，主实验不含初建开销。原有相邻正文与 index `bc8b61d6cc2aa49b42e8bc162303fe19cd09c763` 保留。V3、相对链接和 Git 空白检查通过。
