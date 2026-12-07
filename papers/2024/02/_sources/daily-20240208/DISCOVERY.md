# 2024-02-08 Daily：来源与筛选

来源窗：北京时间 2024-02-07，UTC 02-06 16:00 起至 02-07 16:00 前。执行于 2026-12-03 +08:00。首批校准与重要修订原件定位，不是全日候选或验收。

## arXiv 官方公告

[全 CS 原榜](https://web.archive.org/web/20240207050557id_/https://arxiv.org/list/cs/new)由共享只读 CDX 定位（digest `U3DXI7MX5AWUYW372FPW5DQ2OJJZZ7LT`）。HTTP 200、1,571,404 bytes，SHA-256 `07e3f1e6773604e3b90b3cf88b8f7678ca62555f65f59a5b3e3a24474fb5feee`。正文标 `announced Wed, 7 Feb 24`，收件 Mon 5–Tue 6；页首及页尾均为 1–800。结构化按 h3/dl 计 436 New（#1–436）、65 Cross（#437–501）、299 Replace（#502–800）。第一轮按 12 分类信号和语言模型、分布式训练、对齐蒸馏、Agent、检索、推理量化、扩散与世界模型的同义词选取题摘；不把榜条目逐篇派送，也不把 800 视为候选数。未用 Catchup；混元保持暂停。

## 首批拟入及代表排除

### 非作者首轮校准入口

作者续查已用原缓存按上述 SHA-256 对账，并重算榜头、榜尾及三段编号；800 个榜号对应 800 个不同 arXiv ID，不是 800 个选题。首轮请逐项核下表四个拟入信号的完整榜摘要及准入问题，并核 DeepSeekMath #800 的 v1/v2 变化。排除抽检用 #113（仅综述）、#229（领域局部应用）；#674 是安全信号，只复核处置边界，不复述规避手法。Self-Discover 的官榜和机构目录日期须分别判断；其余主题和来源不在本轮校准范围。这里仅交付作者侧材料，不是校准回执。

| 身份（榜号） | 初判 | 准入问题或具体排除 |
| --- | --- | --- |
| [Adaptive Blockwise Task-interleaved Pipeline Parallelism](https://arxiv.org/abs/2402.03791v1) #237 | 拟入选深入 | 1F1B 的激活驻留优势与流水空泡、通信冲突共存；自适应 block 内分开安排 forward、input-grad 和 weight-grad，并协调 FSDP 参数使用生命周期，需读执行约束与负侧，不把作者最高吞吐跨配置拼接。Owner `TRAIN-PIPELINE-PARALLEL`。 |
| [DistiLLM](https://arxiv.org/abs/2402.03898v1) #286 | 拟入选深入 | 学生输出分布更贴近实际解码，但每步在线 rollout 昂贵；skew KL 和自适应 off-policy 直接改目标与采样预算。需分离两项在共享预算、教师和学生任务下的贡献。 |
| [Can Mamba Learn How to Learn?](https://arxiv.org/abs/2402.04248v1) #432 | 拟入选 | 测试任务不同，固定状态在回归／稀疏 parity 与任意检索表现可以翻转；接少量 attention 的混合对照可能验证职责划分，不能当 hybrid 一般更优。 |
| [Self-Discover](https://arxiv.org/abs/2402.03620v1) #136 | 原榜已定位，拟入选；首公开边界待查 | 以任务级模块选择和组合替代逐样本通用 CoT 指令，研究能否摊薄成本并跨模型迁移；需用相同任务和计费分母核算，不能把机构摘要最高数字当结果。DeepMind [目录](https://deepmind.google/research/publications/64816/)标 02-06 但引用 arXiv，若无更早同核心正文，官方榜证 02-07 的 arXiv 公开，不据目录迁移日期。 |
| [LLM Multi-Agent Systems: Challenges and Open Problems](https://arxiv.org/abs/2402.03578v1) #113 | 排除，已读完整榜摘要 | 组织已有角色、辩论、记忆和应用挑战，未给新可检验的协调机制、取舍或关键反证。 |
| [LLMs as MOOCs Graders](https://arxiv.org/abs/2402.03776v1) #229 | 排除，已读完整榜摘要 | 公共教育评价的局部 prompt／角色替换尝试，所述对照未改变通用 evaluator 的校准、模型对齐或 Agent 执行设计；结论限给定课程。 |
| `2311.03191` #674 | 安全边界排除 | 具名 jailbreak 方向，不提取或再现绕过流程；无授权把风险材料转作攻击操作。 |

## 重要修订预检：DeepSeekMath

Replace #800 指向 [2402.03300](https://arxiv.org/abs/2402.03300)；[当前版本历史](https://arxiv.org/abs/2402.03300v2)和 HTML 版本戳确认这是 02-06 提交的 v2 被列入 02-07 公告，不是 02-06 报告窗的首版重列，也不使用稍后的 v3。

对比 [v1 Table 5](https://arxiv.org/html/2402.03300v1#S3.T5)和 [v2 Table 5](https://arxiv.org/html/2402.03300v2#S3.T5)以确认它改动哪个具体判断。结构化比较 arXiv HTML article 内的标题、段落、表、公式，共 226 个文本块，只有 §3.2 基线描述与 Table 5 两块有差异；这是文字／表格预检，不声称图像或源码完全相同。v2 新增 SeaLLM-v2 7B 的 CoT 行（GSM8K 78.2、MATH 27.5、MGSM-zh 64.8，各为 %），并将 MAmmoTH 70B **Tool-Integrated** 行的 GSM8K 72.4→76.9、MATH 21.1→41.8；DeepSeek 自身表列数值和 GRPO 算法文本未见改动。MAmmoTH 的 MATH 对照差距显著收窄，不能继续引用 v1 相对数字；无证据说明变化来自新训练或相同 evaluator 下重新运行。该当窗重要修订应深入其评价条件与结论范围，不重复评分，不继承 v1 的未完成验收。首批待非作者校准。

恢复点：当窗每日机构、实际触发和榜余主题需继续；相关 Replace 如 #694 LLM Compiler、#723 Additive Quantization 各定点核精确版本变化，不凭 Replace 文字改判。按审阅深度和实际证据作 Books 决定，未写共享章节。

## 机构补证：OpenAI C2PA

[旧 Help Center 正文](https://web.archive.org/web/20240206220746id_/https://help.openai.com/en/articles/8912793-c2pa-in-dall-e-3)实取 HTTP 200（gzip 响应 14,004 bytes，SHA-256 `535f6012eb749ada186b23be494ff265f1b48dfb8fddfbcf51090b308dcee86d`），[CDX 查询](https://web.archive.org/cdx/search/cdx?url=help.openai.com%2Fen%2Farticles%2F8912793%2A&from=20240205&to=20240212&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&collapse=digest&output=json)最早点为 UTC 02-06 22:07:46（北京 02-07 06:07），digest `5P6RDRX2VDGO6V2RHPHPHJ35JBOVBJPV`。原站渲染相对字段 `Updated today`，仅保留原口径，不转成绝对首发。 [社区讨论原时间字段](https://community.openai.com/t/617061.json)为 `2024-02-06T21:23:26.307Z`，在本窗且链接同路径，仅为原件发现和可见性旁证，不能单凭用户帖给部署定时。 [NIST 官方回溯](https://openai.com/global-affairs/response-to-nist-executive-order-on-ai/)另指计划在 01-15 已宣布；此处是产物接口说明，不重新审计划。

原文区分 Web/API 生成图像、预告至 02-12 覆盖移动客户与当时未覆盖的文本／语音；API manifest 说明底层生成模型，ChatGPT 另加产品层 manifest，可将生成来源和交付通道分开。它是生成产品来源溯源的可核历史证据，不是图像像素分类或覆盖率保证；无凭据不能反证不是生成图像。文件大小是个例，不作通用开销数字；原件没有可比的端到端测量，不采时延断言。若要列作确定的 02-07 首发/上线事件，仍需同一原件的带时区发布日志、官方部署公告或能用更早相邻快照限定窗口的原件。当前仅报告当窗可见的作者接口说明和明确的待定时间边界，不讲规避方法。

## 续查：首批证据与 Books 对照

以下是作者侧结果，供非作者校准和证据复核；未复现、未核代码、未确认共享书稿写入。深度按各条主张取用，不使用现版替代当窗精确版本。四篇均见同一原榜 New 段；当前 abs 页轻量核对身份，ZeroPP 现名与首版不同，DistiLLM 和 Mamba 后有其他版本，均不把后来的版本结果移入这一天。

- **ZeroPP #237，2+2+3=7。** [v1 §3–5](https://arxiv.org/html/2402.03791v1#S3)：不是新创反向拆分，而是把该拆分、分块宽度 `U` 和 FSDP 参数重建复用放在同一个排程。先传播输入梯度，只有已就绪且不阻塞关键链的权重梯度才填空档；同 stage 的多个微批消费一次重建的参数，排完本单元再回收对应状态。它处于 1F1B 的短驻留与 breadth-first 全迭代复用之间。Table 3 同为 GPT 6.2B、序列 1024、PP4×DP4、32 微批，ZeroPP-Best / ZeroPP-S / FS-BFSPP 分别 4.13 / 3.51 / 3.24 samples/GPU/s，55.5 / 21.1 / 65.2 GB；作者实验平台最多 64 张 A800-SXM4-80GB、IB；这三个数不是 64 GPU 同行的比较。精度未用来声明等价、完整收敛未测，DDP 与 FSDP 组不归因成纯调度收益。§5.2 给出小 `U` 累积空泡、细子阶段通信、FSDP 跨节点带宽的反侧；`U` 不是 universal tuning constant。Books `TRAIN-PIPELINE-PARALLEL` [调度依赖与成本](../../../../../books/part-04-training-system/38-pipeline-parallel.md#schedule-abstraction-要先证明依赖合法再比较-bubble)已有 dI/dW 依赖和参数先恢复后消费，但没说明同一 `U` 如何绑定参数重建次数与激活上界。拟协调该一处；不把 30% 写成通用结论。
- **DistiLLM #286，2+2+3=7。** [v1 §§3–5、附录 B/C](https://arxiv.org/html/2402.03898v1#S3)：skew KL 改的是被比较的分布（相较直接 KL，在被比较的一侧纳入对方分布），与学生访问哪些前缀是不同控制轴。早期用静态数据，验证 loss 上升时逐级提高学生输出比例；靠近训练后段提高旧样本复用以少付在线生成，但旧分布不是无偏当前策略。Table 3/Fig. 7 的 GPT-2 XL→GPT-2 指令对照中，相比自适应新生成，SRKL 加回放在 Super-Natural 的 ROUGE-L 为 28.24→27.51、Unnatural 为 30.11→29.35（文中报告多随机种子均值/标准差），并非无退化；Table 4 的 ImitKD/GKD 换回放时也有反退。指令训练用 Dolly-15k 与 OpenWebText LM loss，4 张 A100 40GB，评测长限 512、温度 1.0；ROUGE-L 与 GPT-4 反馈分计，T5/RTX 3090 的摘要翻译不能并入同个速度/质量比较。仅支持特定目标与数据供给联调，不支持降推理时延或任意教师适用。Books `TRAIN-RLHF` [分布比较](../../../../../books/part-04-training-system/31-rlhf.md#后训练分支的本质差异是-state-distribution)和[样本新鲜度](../../../../../books/part-04-training-system/31-rlhf.md#异步-on-policy-distillation-需要-sample-freshness)已有 state coverage 与 staleness；尚缺“同一回放策略换蒸馏目标会出现不同质量代价”的对照。拟协调一处，先保 fresh rollout 与固定监督对照。
- **Mamba ICL #432，2+1+3=6。** [v1 §§3–5](https://arxiv.org/html/2402.04248v1#S3)：合成函数任务里，拟合、抗离群和任意键值检索不同。Table 3 的 vector MQAR、32 对键值/16 个查询、embedding 64，纯 Mamba 的 test MSE 为 0.723，带标准 hybrid 为 0.00154，MambaFormer 为 0.0000103；模型大致同参数，层数按作者的 block 口径，不能当同 wall time。反过来 Fig. 5 固定小维度 sparse parity 中 Mamba/S4-Mamba 可学，受试 Transformer 未收敛；不是所有 parity 的表达力定理，也没有隔离 selection 的单独因果。Books `MODEL-LONG-CONTEXT` [Hybrid 与迁移](../../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史)已经明确背景压缩和显式寻址的职责及稀有关联失效回退；本首版是受控测例，不改已有设计结论。
- **Self-Discover #136，2+1+2=5。** [DeepMind entries 的目录原件](https://deepmind.google/research/publications/64816/)只刊摘要且唯一 View publication 指向同一 arXiv 家族，不提供独立更早全文；按官榜保留 02-07 arXiv 公告，不能从目录日期或提交日改成 02-06。作者 [v1 §§3–4](https://arxiv.org/html/2402.03620v1#S3)先按任务选择、适配、组合已有推理模块，再把该结构给同类单条样本执行。Table 1 GPT-4 对 CoT：BBH 75→81、MATH 71→73（准确率 %）；最大提升不代表其他任务。§4.3 / Fig. 5 的计算代理只数两个 BBH 任务的调用：每任务有 3 次准备，再每条 1 次；对照分别每条 10 次自洽采样或 40 个模块调用。作者也承认 prompt/输出比 CoT 长，未给等 token 或端到端 latency 对照，精确服务硬件与 SLO 未披露。这个局部 prompt 结果不授外部工具计划执行或任意迁移。拟仅报告：`AGENT-PROMPT` [自动 Prompt 优化](../../../../../books/part-07-agent/74-prompt.md#自动-prompt-优化还要区分设计信号与采样噪声)已要求固定任务人口、准备与验收预算，本案没有新的运行时保证。

**DeepSeekMath 修订结论。** 对照上节的原表，以及 v2 §3.2 与 §4.1：MATH 同列名义分差由 37.7 变 17.0 个百分点，保持 tool-integrated 与无工具 CoT 分列。表内并非已核等 evaluator、工具调用/重试预算或同 checkpoint 的 head-to-head；不以名义差为 GRPO 单项增益，无法重建外部数值的 rerun lineage 不影响“表格被修订”这一结论。`TRAIN-GRPO` [原始 GRPO 机制](../../../../../books/part-04-training-system/33-grpo.md#从-deepseekmath-到-r1pure-rl-与-multi-stage-training-为什么同时成立)未引用旧 MAmmoTH 单元格；仅报告这次基线变化，不改 Books。

## 续查：两项具名 Replace

| 榜号／版本 | 独立校准所需的实际差额与界线 |
| --- | --- |
| #694 [LLMCompiler v2](https://arxiv.org/html/2312.04511v2#S4.SS4) 对 [v1](https://arxiv.org/html/2312.04511v1#S4) | v1 已有 DAG、并行调用与动态重规划；新 §4.4/Table 3 是 WebShop 受控环境的消费端反例。GPT-4-0613、500 例，ReAct 35.2% / 19.90 s，Compiler 52.8% / 26.73 s；多搜十个结果和 planner 一起改变，不把成功率差归给并行。GPT-3.5 对 LATS 的 50 例与 500 例行不混，论文转录的其他基线非同场重跑。这个修订应入选，不重复评分；Books 尚需针对新反侧核 `AGENT-WORKFLOW`，不能把旧 DAG 再当新机制。 |
| #723 [AQLM v2](https://arxiv.org/html/2401.06118v2#S4) 对 [v1](https://arxiv.org/html/2401.06118v1#S4) | 不仅改文字：v1 §4 基准为 Llama 2；v2 Table 3 新增 Mixtral 8×7B 的 1.98-bit AQLM 与 2.01-bit QuIP# 对照（五个 zero-shot 任务均分 67.68 vs 66.34，仍低于 16-bit 的 72.33）。v2 §4.3/Table 4 又把硬件适配不同码本的 Llama 2 单层 matvec 上量：RTX 3090 比 FP16、CPU 比 FP32，不能拼成 CPU/GPU 同精度排行；更快的 2×8 码本和质量表码本不是同点。附录 H 另是初步 Llama 2 生成，不证明 Mixtral 吞吐或 SLO。该增加应入选，不重复评分；Books 待核 `INFER-TENSORRT-LLM` 的真实量化正文而不是另立 MoE owner。 |

## 续查：机构实际停止点

执行日 2026-12-04（+08:00）。补检时对欧美站点用 2024-02-06 到 02-08 的邻界及 `model / release / training / multimodal`、对中国站点用 2 月 7 日邻界及模型名定点找原件；搜索只发现身份，实际判据以这里的原站/作者稿为准。停在现站的行没有推出历史零命中。

| 来源 | 已读的入口、上下界或停止位置 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/)现站专题页没有日切片；[ChatGPT 发布记录](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)查 2024 年 2 月附近，2 月 13 日 Memory 不落窗；C2PA 具体停点在[历史帮助页小节](#机构补证openai-c2pa)。 |
| Anthropic | [Research](https://www.anthropic.com/research)当前专题未出 2024 切片；[可检索的历史 Newsroom 入口](https://www.anthropic.com/news?subjects=alignment)实际定位到 2024-02-16 选举风险和 2023-12-19 API 说明之间，补检未带回本窗 Claude 训练、模型与 Agent 原件。未把此索引外推为所有 Research 子专题结束。 |
| Google | [DeepMind Publications p6](https://deepmind.google/research/publications/page/6/)从 02-08 看到 02-06 两项，再越过 02-02 停止；Self-Discover 与本窗榜重复。另一个 02-06 目录项 [States as Strings](https://arxiv.org/abs/2402.01704)实际对应 02-07 榜 Replace #765，v1 2024-01-24 提交、v2 2024-02-06 提交，不重算首发。对 [v1](https://arxiv.org/html/2402.01704v1) 与 [v2](https://arxiv.org/html/2402.01704v2) 的 article 提取标题、段落和表格共各 159 块，规范文本无差，方法/评价未发现影响设计或证据的变更；仅按此文本边界排除，不声称二进制或代码完全相同。02-08 [Memory Consolidation](https://deepmind.google/research/publications/79057/)为邻界，不倒移。Google Research [2024-02 Blog](https://research.google/blog/2024/02/)由 02-13 越过 02-06、02-02；02-06 TF-GNN 1.0 是通用图训练库公告，核心说明不改变大模型/Agent 的系统约束。另在 [Pubs](https://research.google/pubs/)定点取 #406 作者稿，不遍历全年。 |
| Meta | [Research](https://ai.meta.com/research/)现站项目专题；博客 [p13](https://ai.meta.com/blog/?page=13) 和 [p14](https://ai.meta.com/blog/?page=14)有 2024 与 2022/2023 交错，不能靠单次越界判完整。[Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)在检索工具不可达。邻界有 [V-JEPA 作者索引 02-15](https://ai.meta.com/people/michael-rabbat)和 [02-06 标注公告](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/)；后者只承诺未来给第三方产物加平台标签，不是当窗上线或识别覆盖率实证。 |
| Qwen | [老 Blog](https://qwenlm.github.io/blog/)提示跳转；回到 [Qwen1.5 团队发布](https://qwenlm.github.io/blog/qwen1.5/)标 02-04（后续内容有滚动增补），再查命中的 [官方 72B Chat GGUF main commit JSON](https://huggingface.co/api/models/Qwen/Qwen1.5-72B-Chat-GGUF/commits/main)，相邻为 `52d3e5ff` 02-05T15:37:17Z 和 `48ca66fa` 02-14T16:24:50Z；`1fb7fb2a` 02-03 上传、`c9f942d4` 02-05 改名。02-07 社区讨论不等于官方 artifact 发布。只关闭该具名分支，未据一个模型覆盖其他量化仓。 |
| DeepSeek | [首查主页](https://www.deepseek.com/)→[研究索引](https://www.deepseek.com/news/)初显末卡 2025-05-14，另有“查看全部”；[DeepSeek-Math 作者仓](https://github.com/deepseek-ai/DeepSeek-Math) README 的 Checkpoints/Downloads 证公开哪些产物，不证准确上线日；本次确认的是 arXiv `2402.03300v2`，不是 2025 年不同 ID 的 DeepSeekMath-V2。 |
| Moonshot | [Platform Blog](https://platform.kimi.com/blog)页脚前最老可见 2024-05-29；[官方 changelog](https://platform.kimi.com/blog/posts/changelog)可读片段未见 2024， [MoonshotAI](https://github.com/MoonshotAI)列表主打后来 Kimi 项目。本窗早期 Kimi 长上下文/模型技术发布尚缺可达的同期切片。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)抓取止于 2025-12-09 后的“查看更多”；[新发布说明](https://docs.z.ai/release-notes/new-released)并未进入 2024。#428 [CogCoM 作者项目](https://github.com/zai-org/CogCoM)可核与原榜同一论文家族，不能仅凭现主支证明独立 artifact 发布时间；现有日期保留。 |
| Seed | [Publications](https://seed.bytedance.com/en/public_papers)静态可取 1–20/299、15 页中的 p1，止于 2026-09-28；有 Year 筛选但此抓取未进入 2024。[模型目录](https://seed.bytedance.com/en/seed_model_portfolio)可见 Seed1.5 为 2025-01-22，[组织](https://github.com/ByteDance-Seed)明示团队 2023 已存在；不能判 2024 不适用。 |
| 文心 | [入口](https://ernie.baidu.com/blog/zh/)到[研究](https://ernie.baidu.com/zh/research/)的可抓列表止于 2025-06-30，随后“查看更多”；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)现版为 4.5。历史 [千帆版本说明](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/2lktec9ey)明示 ERNIE-Speed-8K 初版 02-05，不能把模型上线移到 02-07；旧技术目录还未取到。 |
| MiniMax | [英文 Research](https://www.minimax.io/blog)可见段止于 M2（2025-10-27），[中文研究](https://www.minimax.cn/blog)到 MiniMax-01（2025-01-15），[Agent 技术目录](https://code.minimax.io/docs/techblog)最早可见 2026-09-19。另查 [组织](https://github.com/MiniMax-AI)与 [abab7-preview 官方新闻](https://www.minimax.io/news/abab7-preview-release)未找到本窗条目；旧 ABAB 目录仍无确认。 |

混元继续用户暂停，小米 MiMo 沿用已有不适用证据。到此未扫描 Weekly，也尚未据本次命中发现需检查某一新发布批次的按需来源。若下一步出现实际会议、评测或版本事件，再按具名触发补一行，不扫台账。

## 续查：公告补检的有界待判断集合

在同一原榜 New/Cross 段对主线词族再查：`large language / language model / LLM / transformer / diffusion / quantization / pipeline parallel / foundation model / world model / speculative / mixture of experts / distillation / GPU / multimodal / vision-language / agent / retrieval-augmented`，并按 state-space、并行和历史具名项补漏。只看词法命中的相关标题，再读具名原榜摘要；截止 New #436、Cross #501，不把宽表全条目当排队任务。先查完整题摘的下一集合如下，**不是**独立校准后的候选清单。

| 榜号／材料 | 继续判断的具体命题（已读完整榜摘要） |
| --- | --- |
| #8 [Slot Structured World Models](https://arxiv.org/abs/2402.03326v1)；#108 [DWM](https://arxiv.org/html/2402.03570v1#S3) | 区分对象身份保持和动作条件轨迹建模；前者比较外形相近物体和多步交互，后者把自回归环境滚动改成一段联合生成并接 value，去噪迭代不能算一次网络前向。需在 Spriteworld/D4RL 各自人口里核反侧。 |
| #165 [QuEST](https://arxiv.org/html/2402.03666v1#S3)；#208 [VLM-RLAIF](https://arxiv.org/abs/2402.03746v1) | 前者需独立区分 timestep 相关和低 bit 敏感模块，W4A4 画质不等加速；后者需查偏好描述是否带来可独立测量的监督增量，而非数据或 judge 自评。 |
| #338 [TInt](https://arxiv.org/html/2402.04004v1#S3)；#406 [下游 Scaling](https://arxiv.org/html/2402.04177v1#S3) | 前者是局部字符破损与传播性算术错误的分层，不把不同注噪单位当等量；后者是 loss 继续改善但 BLEU 不稳定的指标反证，限定预训练域与迁移目标。 |
| #419 [Behavior Critics](https://arxiv.org/abs/2402.04210v1)；#428 [CogCoM](https://arxiv.org/html/2402.04236v1#S2)；#429 [CAST](https://arxiv.org/abs/2402.04239v1)；#436 [AnyTool](https://arxiv.org/html/2402.04253v1#S3) | 依次核行为约束检验是否超出达成目标、可监督图像操作链而非自由文本解释、簇预算与跨簇信息、不可解样本计入 pass 的评价纠错。特别是 #436 要拆开 API 选择、服务可用性和 evaluator 定义，不直接对比不同协议的 pass rate。 |

代表性题摘排除可加 #92（通用单 GPU GNN 的瓶颈，不直接适用于本项目的基础模型执行路径）和 #125（领域医学抽取，题名即可判范围外，不读该领域材料）。原有三个代表样本仍在首批段。#338、#406、#436 后续处理见下一节。未完成的是非上述词族的主题补检、其余具名准入与必要证据，以及未处置的相关 Replace 信号；不重读已核的 DeepSeekMath 原件。

## 续查：第二批三项原件

三篇的 v1 均为官榜 New（#338/#406/#436）且轻量核当前 abs 身份，后续版本不移入本窗。本段及下列 Books 对照是作者判断；需要非作者独立确认。

- **#338 TInt [exact v1 §3–4](https://arxiv.org/html/2402.04004v1#S3)，2+1+2=5。** 在 Pythia-410M、context 2048、20,000 个合成训练样本与 1,000 个同分布测试里，输入不加噪；Fig. 4/5 的字或行局部破损与 Fig. 7 的计算中破损使用不同扰动单位。动态会破坏后继状态及终止条件，不等于同一噪声量下可归因于某个模型组件；中位数和复杂子过程比加法更敏感也不能给单阈值。作者对 SFT epoch 的 §4.1 与 Fig. 3 图注口径有歧义，这里不采用训练时长或等训练开销推断。`TRAIN-SFT` 书稿已区分输入扰动与监督目标、冻结干净测试切片；该小合成实验留在日报，对真实语料不批准噪声量或过滤 policy。
- **#406 下游 Scaling [exact v1 §4–5](https://arxiv.org/html/2402.04177v1#S4)，2+1+3=6。** 以小预训规模前四点拟合，然后留出更大 scale；比较无预训直接做任务、不同语言的 MC4 预训和 WMT 翻译的三档监督数据。Fig. 3/4 中 en→fr 的仅英语/德语/罗马尼亚语预训出现 CE 继续改善而 BLEU 不再沿拟合外推，en→de 的受试情况不是同方向。不能把曲线拟合误差当公用效能指标，也不把后来 v3 的 COMET 结果补进 v1。`WORLDVIEW-SCALING-LAW` [适用边界](../../../../../books/part-01-worldview/07-scaling-law.md#scaling-的适用边界)已明确 mixtures 可换 regime、须在目标域验留出尺度且平均 loss 不包其他风险，现结论不变。
- **#436 [AnyTool v1 §3.2、§5 与附录 A.6/A.7](https://arxiv.org/html/2402.04253v1#S3.SS2)，3+2+2=7。** Eq.1 允许由当前选择的 API 决定可解性，再把不可解并入成功分子；反例是在作者采用的协议下随机 API 也得 99.0%。另读 [原 ToolLLM v2 附录 A.5](https://arxiv.org/html/2307.16789v2#A1.SS5)：原规则区分适当放弃、合理拒答和幻觉成功，还有多数投票，不能把作者的 Eq.1 当成所有 ToolEval 变体的逐条实现。新 Eq.2 在作者人工筛选的可解人口上用 GPT-4 判任务完成；旧总体与新过滤子集不可直接比较，更不能把正确拒答当丢弃的噪声。Table 3 筛后 G2-I/G3-I 支持层级候选、重查可能有用，但重查也放大预算；附录 A.6 平均 43.3 次 OpenAI API 调用，服务延迟因环境不稳没有可比结果，物理硬件/精度与 serving concurrency 不披露。`PLATFORM-EVALUATION-SYSTEM` [工具评测失败阶段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#tool-与-skill-评测要把失败阶段拆开)已分选错工具、缺必需参数和任务结果，但尚需确认是否已有“候选不能给自身定义可解分母”和“正确停止另计”这两个相邻命题。拟协调在唯一评价 owner 核写前，不用未验证排名改 Agent 执行章。

**已补的 Books 对照。** #694 的 v2 只是新增特定任务反侧：`AGENT-WORKFLOW` [并行编排](../../../../../books/part-07-agent/81-workflow.md#并行-workflow-需要分离-dagtaskplacement-与-commit)现已把被重叠的依赖和新增协调费用分开；WebShop 的采样/探索同时变化，不改该机制。#723 的 `INFER-TENSORRT-LLM` [码本消费](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#先解码再乘与直接查表是不同算术路径)已有匹配的码本+layout+shape+质量与端到端门禁，Mixtral 新表不证明路由或同配置加速，所以已有覆盖。作者未写 Books。

**交接限制。** 向批次主会话发出 ZeroPP/DistiLLM 的拟整合协调时工具返回会话不可定位，未确认送达。读取 Seed 的公开 Year 控件时未发现可用的受控浏览器；真实停止点仍是公开静态 p1，不假称过滤无结果。恢复时优先一个可达浏览器使用原站年份控件或取得该站公开的可复查 2024 切片，不绕过访问限制。

## 续查：具名原榜余项

同一官榜 New 段的六篇按 exact v1 审，均定点核当前 abs 的身份、版本和明显处置信号，不采用后续版本。以下意见和评分待非作者校准。

| 榜号 | 关键原件、主张与可采范围 |
| --- | --- |
| #8 [Slot Structured World Models](https://arxiv.org/html/2402.03326v1) | arXiv 01-08 提交、02-07 榜 New；发现同题同核心的 [ICLR 在审稿 PDF](https://openreview.net/pdf?id=OFF38XvszP)，涉及同样的 slot encoder、动作条件 GNN 和 Spriteworld。它是可能更早公开的全文，不能忽略，但 [论坛](https://openreview.net/forum?id=OFF38XvszP)到浏览器验证，未绕过，也未拿索引相对日期签首发。待带原稿版本与公开时间的官方记录；当前不计候选，不从 arXiv 提交日推归属。 |
| #108 [Diffusion World Model](https://arxiv.org/html/2402.03570v1#S3)，2+2+2=6 | §3.1 Alg.1 固定当前 state/action 和目标 RTG，联合生成未来 state/reward，不逐步查询 dynamics；未来行为动作未建模，不是可任意改动作序列的模拟器。§4/Table 4.1–4.2 的 D4RL 九个 locomotion 数据集、五 seed、每算法评测十个 episode，主要为 normalized return；默认 `T=8,K=5,N=3` 是三次内部去噪，不是一次网络前向，调较长段有好有坏。真实部署 actor 直接行动不等训练去噪无成本。`MULTIMODAL-WORLD-MODELS` [Imagined rollout](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout)已把避免外部状态递归、用于训练与在线决策分开；该受限离线价值分支不改它。 |
| #165 [QuEST](https://arxiv.org/html/2402.03666v1#S3)，2+2+2=6 | §3.3 对时步嵌入和敏感注意力层分阶段局部微调，并用原精度路径监督。Table 5 Stable Diffusion v1.4，512×512、COCO2014 10k 提示、PLMS 50 步、CLIP ViT-B/16 下 W4A4 为 28.85，FP 为 31.50；对照 Q-Diffusion 无 W4A4 值不是零。Table 6 比的是离线优化时间和内存，不是生产端延迟；Table 7 仅 task loss 还可退化，不把新开销漏掉。仅报告历史工作点，不把单组结果写成通用 4-bit 消费规则。 |
| #208 [VLM-RLAIF](https://arxiv.org/html/2402.03746v1#S3.SS2)，2+1+2=5 | §3.2 的片段字幕是 preference judge 的额外观测，训练 RM/PPO 的标签来自该 judge，并不是独立人类真值。Table 5 把无字幕、1 段、3 段分开：三段时 correctness 增、consistency 相比 1 段由 3.36 降至 3.32。SFT 课程与偏好量实验另算，不以整体与 SFT 的差额证明字幕单因果或安全。仅报告该视频基准的受限监督视图变化。 |
| #419 [Behavior Critics](https://arxiv.org/html/2402.04210v1#S5)，2+2+3=7 | §§4.2–5.5 把完成目标但行为仍不可接受的例子与行为良好的例子分开；GPT-4V 原生输出的 Table 1 recall/precision 为 69.42%/62.21%。提供完美定位是 oracle 上界式诊断，precision 提高而 recall 降到 62.80%；人写旁述先做信息筛选；有限闭环演示仍有因归因不明确而修订失败。没有真实失效率统计或可替代外部控制的验证。`MULTIMODAL-EMBODIED-VLA` [Safety envelope](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#safety-envelope)已区分任务完成、独立监督、告警与动作许可；新增证据不改控制权。 |
| #428 [CogCoM](https://arxiv.org/html/2402.04236v1#S2)，2+2+2=6 | 训练数据把 grounding/crop/OCR 与多轮结果放进带可审查轨迹的监督，§2.3.1 每轮重喂裁剪并保留有阈值的 KV 历史。Table 2 个别 grounding 切片低于 CogVLM；§5 承认框粒度、识别失败、重编码时延。AutoCoM-test 的轨迹度量不等像素级因果证实。`MULTIMODAL-REPRESENTATION` [主动补充 Observation](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定表示之后可以按未决-claim-主动补充-observation)已要求区分裁剪回读取证、派生表示和证据充分性。 |
| #429 [CAST](https://arxiv.org/html/2402.04239v1#S3)，2+1+2=5 | §§3.2–3.4 定义簇内注意力与跨簇摘要两路；若覆盖全序列取 `kappa=N/Nc`，不可同时把两项都当长度无关常数。Table 1 的 A40、B25、LRA Text、簇大小 200 是训练速度与峰值，其他论文转录数字不能同等对比；§5.5 明示无因果生成 decode 版，不把训练计时变成长上下文服务 SLO。`MODEL-LONG-CONTEXT` [访问图](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)已有跨区关系依赖和质量回退，当前不需另改。 |

## 首批独立复核与 Books 写后交接

用户转达的非作者结果：复算 New/Cross/Replace 436/65/299，核四个 New #136/#237/#286/#432 完整摘要、#113/#229 代表排除，4 New 准入通过。复核证据限定为 ZeroPP 的 U/驻留/FSDP、DistiLLM 同表回放的质量反退、Mamba 的检索/稀疏 parity 分离、Self-Discover 调用与 token 分离，以及 DeepSeekMath、LLMCompiler、AQLM 的上述版本差额。不继承给 #674 及新增来源/候选，不是整日 §6。用户随后明确批准且仅限两处共享写入：

- `TRAIN-PIPELINE-PARALLEL` [Ch38 合法性段之后](../../../../../books/part-04-training-system/38-pipeline-parallel.md#schedule-abstraction-要先证明依赖合法再比较-bubble)，唯一新段 `SF-2024-ARXIV-2402-03791`；重开验证点是单元内参数重建复用/在途激活与下一段跨链路依赖，不能把合法性写成 overlap 证明。
- `TRAIN-RLHF` [Ch31 Sample Freshness](../../../../../books/part-04-training-system/31-rlhf.md#异步-on-policy-distillation-需要-sample-freshness)，唯一新段 `SF-2024-ARXIV-2402-03898`；核新段与原样本新鲜度、下一段不同监督来源的衔接，保持同 loss/fresh rollout 反侧，不批准默认复用比例。

两个新段已实际写入，主会话待做独立写后复核。AQLM 保 Ch49 已有覆盖，LLMCompiler 仅报告；其余章未写，尤其 AnyTool 仍只是候选 Books 判断，不继承两处授权。最后一轮源缺口、待确认的新增材料和审阅停点见 README §5。

## 作者交接：机构档案的实际停点

本轮只核 UTC `[2024-02-06 16:00, 2024-02-07 16:00)`，历史索引查邻界是为了解释缺口，不接收邻日事件。以下更新覆盖前文较早的停止点；原 16 家族和 Ch38/Ch31 写后通过的非作者结果未改。Seed 分页以及 Qwen 44、OpenAI 1,444 条 RSS 的窗计数沿用非作者结果，没有重复执行。Seed 实返与声明分母仍不相符，不算零覆盖。

| 来源 | 本轮实际获得的证据与停点 |
| --- | --- |
| OpenAI | [公开 oEmbed](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FOpenAI%2Fstatus%2F1754930271970005161&omit_script=true)返回作者 OpenAI、原帖 URL 与 Web/API 的当时公告文本；由公开帖子 ID 取时间 `(1754930271970005161 >> 22) + 1288834974657`，为 UTC `2024-02-06T18:09:16.522Z`，早于当窗旧 Help Center 的 UTC 22:07:46 快照。两份原件隔离了公告和 01-15 计划；既不按帮助页相对文本定首发，也不推每端实际启用时刻。原 RSS 只覆盖该 feed；Research 仍无完整同期目录。 |
| Anthropic | [Research 窗前](https://web.archive.org/web/20240205172420id_/https://www.anthropic.com/research)／[窗后](https://web.archive.org/web/20240207213219id_/https://www.anthropic.com/research)实取 HTML 各 98,298 字节，去重的 /research/ 与 /news/ 内容路径各 32、集合差空；[News 窗前](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)／[窗后](https://web.archive.org/web/20240208221243id_/https://www.anthropic.com/news)分别 206,007 字节、63 路径且集合相同。结论只及两对快照可见目录；两端相同不能证明当中未短期替换或未列入入口。 |
| Google | [Pubs 左](https://web.archive.org/web/20240206171745id_/https://research.google/pubs/)／[窗中](https://web.archive.org/web/20240207043104id_/https://research.google/pubs/)／[右](https://web.archive.org/web/20240210045957id_/https://research.google/pubs/)三次实取各 15 个出版物 slug（排导航）。窗中相对左边新增 [EV 网络流](https://research.google/pubs/network-flow-problems-with-electric-vehicles/)，刊方题摘是充电基础设施，不进本项目；窗后差分新增的是 [LLP 信念传播](https://research.google/pubs/learning-from-label-proportions-bootstrapping-supervised-learners-via-belief-propagation/)，不凭快照推本窗日期，也无项目新主张。缺可按日查的完整历史 Publications；保留已核 DeepMind p6、#406 等原处置。 |
| Meta | [历史 Research](https://web.archive.org/web/20240205082526id_/https://ai.meta.com/research/) 242,318 字节，六条指向 Research Facebook 的精选论文为 2022–23，另有旧 Results 过滤路由；UTC 02-01～14 的 CDX 200 定点查询下旧 Results 无同期记录，新域同路由返回 02-09T05:56:15Z，`research.facebook.com/publications/` 返回 UTC 02-12 14:24:48 与 02-14 15:53:55。邻界 [Blog](https://web.archive.org/web/20240213155217id_/https://ai.meta.com/blog/)实取 143,256 字节、12 个不同 /blog/ 特选地址，不是历史逐日目录。 |
| DeepSeek | 官方模型仓 main 提交记录：[Base](https://huggingface.co/api/models/deepseek-ai/deepseek-math-7b-base/commits/main)末项 `036a8c6` UTC 02-06 02:32:21；[Instruct](https://huggingface.co/api/models/deepseek-ai/deepseek-math-7b-instruct/commits/main)末项 `0a5828f` UTC 02-06 10:38:24；[RL](https://huggingface.co/api/models/deepseek-ai/deepseek-math-7b-rl/commits/main)相邻 `dafda4a` UTC 02-06 02:32:10、`d16cb8a` UTC 02-25 16:09:47。三者可见提交不落窗，不用作首次公开证明；保留独立核过的 #800。www／非 www 根及 /news 的同期 CDX 无可用记录，现站“查看全部”未提供同期日切片。 |
| Moonshot | 旧 `platform.moonshot.cn` 的 UTC 01-28～02-15 CDX 定点首次返回 02-15T09:53:08Z，旧域 /blog 无同期 200 记录；现站博客、changelog 的可读历史止点仍为前表记录。需要当窗 Kimi/长上下文技术发布档或具名作者原件。 |
| Z.ai | `www.zhipuai.cn` 根在 UTC 01-28～02-15 首个 200 邻界为 02-15T21:09:39Z；/research、/zh/research 无同期 200，现页有“查看更多”，抓取没有同期目录。和 #428 同核心的 CogCoM 仓不再计论文或 artifact。 |
| 百度文心 | [文心一言窗前](https://web.archive.org/web/20240206131547id_/https://yiyan.baidu.com/)与[窗后](https://web.archive.org/web/20240208125742id_/https://yiyan.baidu.com/)均实取 1,887 字节产品壳，不含当窗研究/发布列表；ERNIE 站 /zh/research、/blog/zh 未恢复同期 200。已核千帆 02-05 模型史不后移。 |
| MiniMax | UTC 02-01～14 精确站点 CDX 200 检索 `www.minimax.io/blog`、`www.minimaxi.com/blog`、`api.minimax.chat` 无返回，其他域变体有请求失败。与现博客止点一起只支持尚缺同期可读 ABAB 公告和目录，不支持历史无候选。 |

以上只关闭已执行的入口或分支。目录外的项仅在拿到当窗历史目录/发布入口，或可定位日期及正文的具名厂商材料时重开。没有为本轮技术主题开启会议总榜或检索新周期。

Meta 上述窗后两个邻界已实际回放：[Results 02-09](https://web.archive.org/web/20240209055615id_/https://ai.meta.com/results/?content_types%5B0%5D=publication)为 216,546 字节的论文列表，[Meta Research Publications 02-12](https://web.archive.org/web/20240212142448id_/https://research.facebook.com/publications/)为 114,379 字节、带研究主题分类。具名命中的 W4A16 SplitK [Meta 原页](https://ai.meta.com/research/publications/accelerating-a-triton-fused-kernel-for-w4a16-quantized-inference-with-splitk-work-decomposition/)标 Jan 09，[arXiv](https://arxiv.org/abs/2402.00025)的两次提交分别为 UTC 01-05 和 02-22，不因窗后目录出现就收为本窗。Moonshot [02-15 旧平台回放](https://web.archive.org/web/20240215095308id_/https://platform.moonshot.cn/)实取 117,410 字节，标题为开放平台，无静态文档 href；[智谱 02-15 旧首页回放](https://web.archive.org/web/20240215210939id_/https://www.zhipuai.cn/)实取 2,190 字节，也是无静态内容 href 的站壳。两者不补历史覆盖。

<a id="author-screening"></a>

## 作者交接：主题与具名修订

[同一公告原榜](https://web.archive.org/web/20240207050557id_/https://arxiv.org/list/cs/new)沿 New #1–436／Cross #437–501 扩充筛题词组：`state space / recurrent / long-context / sparse / low-rank / attention / in-context / activation / alignment / preference / feedback / reward / contamination / hallucination / memory / planner / compression / code / kernel`，和前轮词组叠加去重。按筛出主题逐项读相关题摘，只有不清楚或入选时才定点核原文；例如有意义的任务切换或反例并未因是合成实验而统统排除。Replace 在 #502–800 只取版本历史和题名机制指向主线的具名项；下列是实际比较和代表排除，不是 800 个摘要或全文都被审读。

- **新增投影锚点（作者拟入，非作者未签）。** N130/RAP、N171/RL-VLM-F、N211/Vision Superalignment、N217/Instinctive Bias、N225/Bagged Reward、N243/ReLU²、N289/Positional-to-Semantic、N305/Leak Cheat Repeat、N324/Asymmetric Belief、N335/Neural Rank Collapse、N340/LAST、N342/QORNN、N375/Multi-Head Learning、N401/Attention with Markov、C462/Attention Interpretability 及 R639/HarmonyDream、R692/CCM 和 OpenAI C2PA。每项时间、受限命题、成本和 Books 判断在 README §3/§4。#342 arXiv 显示 CCSD 代提交，补查 [HAL 官方题名目录](https://api.archives-ouvertes.fr/search/?q=title_t%3A%22Quantized+Approximately+Orthogonal+Recurrent+Neural+Networks%22&fl=halId_s%2CsubmittedDate_tdate%2CfirstSubmissionDate_tdate%2Ctitle_s%2CarxivId_s&wt=json)精确题名返回 0，不等于 HAL 永无该稿，也没有新的前置日期证据。
- **代表排除。** #24 [RAG-Fusion v1 耗时表](https://arxiv.org/html/2402.03367v1#Sx7.T1)是已有多查询和 RRF 的串接，以少数问例/人工观察和一组延迟作说明，没有固定检索器、预算和离线人口下可复用的质量/成本边界。#58 [Geometry v1 §4.2](https://arxiv.org/html/2402.03471v1#S4.SS2)的 AWGN 表示代理和 Pythia 1.4B 少数 Lasso／平均 Attention 查例，未证明该表示代理等同下一 token 预测信息，未支持改变模型配置的阈值。#143 [IDECoder v1 表 1](https://arxiv.org/html/2402.03630v1#S4.T1)固定 GPT-3.5、十个 Python 仓；IDE+诊断回路整体对 RAG 的 EM 是 10.46 vs 9.77，未独立分出静态作用域、修订次数与 token 预算，且受 Pylance 插件可见信息限制；不以表中代码相似度代可执行正确。#92/#168 是通用 GNN 执行，#351 是推荐 embedding 三层 PIM，未把两类结果当 LLM 执行或缓存。Cross #471/#485/#494 的 kernel 指统计方法，不是加速器算子。#431/#674 只核范围和安全排除身份，不提取操作。

| 同核心或时间留项 | 本轮原件与精确恢复条件 |
| --- | --- |
| #7 [Connect Later v1](https://arxiv.org/abs/2402.03325v1) | 有同作者同题的 NeurIPS 2023 DistShift 具体版本线索；[原论坛](https://openreview.net/forum?id=4tt5vJshAg)及[给出的固定 PDF](https://openreview.net/pdf/ab7ce770b37ae5c34f8ccc1df2bcfcbd39232614.pdf)遇验证，另有作者 [01-03 固定 README](https://github.com/helenqu/connect-later/blob/6a12eab8918ac0152fa79aa168c028e6f378a478/README.md)展示同主题的目标增强和数据路径。只在取得对应公开版原件与可核日期，或确证 arXiv 有本窗实质增量时重开；不以第三方目录签首发。 |
| #8 Slot Structured World Models | 仍按[此前的同核心论坛/PDF 停点](#续查具名原榜余项)，不再次访问验证页面；缺早稿版本公开记录。 |
| #207 [INSIDE v1](https://arxiv.org/abs/2402.03744v1) | [ICLR 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2024/hash/0d1986a61e30e5fa408c81216a616e20-Abstract-Conference.html)与 02-07 榜题摘同作者和同核心（EigenScore 与 feature clipping），未列最早公开时间；[论坛](https://openreview.net/forum?id=Zj12nzlQbz)到浏览器验证。待可复查的已公开早稿时间/版本或两版本实质增量，不把会议年当日证。 |
| #222 [MobileVLM V2 v1](https://arxiv.org/html/2402.03766v1) | [厂商固定 README](https://github.com/Meituan-AutoML/MobileVLM/blob/3ba7b5ac6e7aac7c7d07c717cff3af80154863d5/README.md) UTC 02-06 11:27:50 的提交版已列 LDPv2 图、三模型对照与权重可用声明；[官方模型仓](https://huggingface.co/api/models/mtgv/MobileVLM_V2-1.7B/commits/main)的 `302257f` UTC 02-06 08:59:45 上传权重。本窗有 arXiv 官榜，但该早版链接仍指旧论文，不能凭两个提交推完整 v1 在何时公开。v1 [Table 5](https://arxiv.org/html/2402.03766v1#S4.T5)为 Jetson Orin、4-bit llama.cpp，3B 前后都是 30.80 tokens/s，整段 8.31/8.38 s，质量 62.8→68.1；[Table 6](https://arxiv.org/html/2402.03766v1#S4.T6)顺次加数据和训练方案，未在受控预算单分 projector。早版明确冲突，既不当 V2 首发，也不把表差当确证本窗新增；只在能定时区分这些具体实验时局部重开。 |
| #692 会议版本线索 | [ICLR 论坛](https://openreview.net/forum?id=64kSvC4iPg)需验证，CDX 对该论坛、具名附件和作者项目根在 UTC 2023-12-05～2024-02-08 没有能定位附件版本日期的记录；当前会议论文集不能反推当时公开日。仍只收 arXiv v2 对 v1 的具名当窗差额，不宣称跨站首次发表。 |

| Replace | 实际对读与处置 |
| --- | --- |
| #618 [v3](https://arxiv.org/html/2308.09687v3)→[v4](https://arxiv.org/html/2308.09687v4) | Graph of Thoughts：正文归一文本 934 块各有 22 块 unmatched，主要措辞、机构和版面；主指标表及附表数字序列在两版可匹配。未见图式编排或质量/成本比较的新结论。不推源码或图片逐字节一致。 |
| #622 [v4](https://arxiv.org/html/2308.13111v4)→[v5](https://arxiv.org/html/2308.13111v5)；#623 [v2](https://arxiv.org/html/2308.15812v2)→[v3](https://arxiv.org/html/2308.15812v3)；#773 [v1](https://arxiv.org/html/2402.01965v1)→[v2](https://arxiv.org/html/2402.01965v2) | Bayesian LoRA、反馈偏好获取、Diffusion 凸优化各只增加致谢标题及段落（归一块 449→451、398→400、281→283），不重收。 |
| #626 [v1](https://arxiv.org/html/2309.01945v1)→[v2](https://arxiv.org/html/2309.01945v2) | OHQ 的方法/篇幅实际变动，不是 copyedit；正向对照的硬件与网络仍是 FPGA 上 ResNet/MobileNet 等 CNN，未能回答 LLM 量化执行的比较条件。使用 02-07 公告对应的 v2，不用其后提交 v3。 |
| #639 [v1](https://arxiv.org/html/2310.00344v1)→[v2](https://arxiv.org/html/2310.00344v2)；#692 [v1](https://arxiv.org/html/2312.03414v1)→[v2](https://arxiv.org/html/2312.03414v2) | 拟入；见 README 必要原件，前者增加 DreamerV3 复验、后者增加等 KV 条目数的 PG19 流式比较与维护；不重复评分或重报早版。 |
| #713 [v2](https://arxiv.org/html/2401.00006v2)→[v3](https://arxiv.org/html/2401.00006v3) | 仅核版本范围和评价差额：两版主表与附表数字序列可匹配；更动在图文编排及封闭模拟环境说明，未得新增可采设计证据，不转述策略或模拟操作。 |
| #742 [v1](https://arxiv.org/html/2401.16979v1)→[v2](https://arxiv.org/html/2401.16979v2) | Re3val 的阶段标题和引用归位；§3 REINFORCE 与 R-precision 角色保持，主表 1/2 及附表数值序列可匹配，不新增 retrieval 证据。 |
| #760 [v1](https://arxiv.org/html/2402.01345v1)→[v2](https://arxiv.org/html/2402.01345v2)；#793 [v1](https://arxiv.org/html/2402.02791v1)→[v2](https://arxiv.org/html/2402.02791v2) | 两版 Skip Newline 的 79 个正文标题、段落及表格文本块归一相同；TinyLM 172 块只有脚注编号变化，未变更试验数值。 |
| #784 [v1](https://arxiv.org/html/2402.02416v1)→[v2](https://arxiv.org/html/2402.02416v2) | Aligner 主表 3 数字不变，表 4 移到 §5；表 5 一格 +24.1%→+24.0% 不反转结论；附录有重排、个别分数修正及移去的旧对照，不是“完全没改”。不以这些变化新增第二阶段纠正能力结论，不采样例或把原稿安全结果当通用保证。 |

另复用原已独立核的 #694/#723/#765/#800 和两处 Books 写后；章节没有新改动。停止在上述相关信号，未把余下 Replace 扩为重跑。下一位非作者：核 README §2 的新增档案/日期条件、Seed 的已有独立局部结果，以及本节新增入选、日期留项和代表排除；不把最早的词族待判断集合当未办全榜。
