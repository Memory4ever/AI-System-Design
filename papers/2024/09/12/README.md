# Daily Research — 2024-09-12

**规范：** V3
**窗口：** 2024-09-11 ～ 2024-09-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:01:14+08:00

## 1. 结论

FLoRA 把异构 rank 的因子拼成同一份精确加权增量，避免直接对因子平均产生的交叉项。广播形状仍随各端 rank 之和扩张，Ch30 已在联邦聚合一节加入该接口和费用边界。Pixtral 12B 同日公开的安装工件支持交错图文输入，实际代码保留可变图像网格，同时仍会把像素重采样到 patch 尺寸。两项均未用作者后到的评测或产品能力替换当天证据。

恢复 arXiv 当日公开原榜 355 New、62 Cross、243 Replacement。主题筛选后留 25 个家族，含当日精确论文、重要修订与独立工件。源缺口保留在 §5，25 项均通过独立复核，其中 5 项深入审阅、20 项标准审阅。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 当前精选，以及 [API 日志](https://developers.openai.com/api/docs/changelog) 08-29 Assistants→09-12 o1，定点回读 [o1 原公告](https://openai.com/index/introducing-openai-o1-preview/)。 | 受阻 | o1 属窗后。旧 Research 09-11 日级目录未恢复。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[Enterprise](https://www.anthropic.com/news/claude-for-enterprise) 09-04 的精确公开日和围绕目标日新闻目录回放清单。 | 受阻 | 当前新闻精选不能当历史完整日档。同期抓取范围及实际状态留来源明细。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/) 可见 08-21→09-07 的选编，[Google Research 年筛](https://research.google/pubs/?category=2024) 730/49 但无公开日字段。精确 [NotebookLM Audio Overviews 作者原公告](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/) 与 [Gemini API 日志](https://ai.google.dev/gemini-api/docs/changelog) 及 [Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | NotebookLM 的原站时刻、机器手博客和 GDPO 后到条均窗外；DemoStart/GDPO 的本窗论文使用 arXiv 当日原榜。其他研究历史日级字段不足。已知停止身份未访问。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 当前精选、[AI Blog p10](https://ai.meta.com/blog/?page=10) 08-29→09-18，及 [Meta 工程档 2024-09](https://engineering.fb.com/2024/09/) 当期原件。 | 受阻 | [数据中心制冷](https://engineering.fb.com/2024/09/10/data-center-engineering/simulator-based-reinforcement-learning-for-data-center-cooling-optimization/)公开北京时间 09-11，但为 HVAC 应用，未进入 AI 基础设施机制。精选缺完整 FAIR 日期段。 |
| SRC-QWEN | [官方博客 p6](https://qwenlm.github.io/page/6/) Qwen2-VL 08-29→Qwen2.5 09-19，可见段无 09-11 发文。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/) 与 [DeepSeek-V2.5 版史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main) 定点分开既有权重、tokenizer 与实际 API 变更。 | 已检查 | 可读的既有 V2.5 事件不构成本窗重新发布。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)、[组织](https://github.com/MoonshotAI) 与 [平台旧更新](https://platform.moonshot.cn/docs/changelog) 2024-09 的月份记录。 | 受阻 | `$web_search` 缺同期可定日工件，沿已知站点验证的停点。 |
| SRC-TENCENT-HUNYUAN | 用户全源及同身份停止，未发送请求。 | 受阻 | 用户明确恢复且原入口可读后才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3) 09-10→09-12，[发布说明](https://docs.z.ai/release-notes/new-released) 后到历史、[组织](https://github.com/zai-org) 现行索引。09-12 视频通话及 KDD 披露另属下一日期的去重线索。 | 受阻 | 新闻夹窗无 09-11 条，完整研究档未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 与 [公开论文](https://seed.bytedance.com/en/public_papers)，定点查询 2024 分页。 | 受阻 | 本轮论文三页返回 0 条正文但 `total=52`，博客仅后到两条缺同日报名身份。不能当零发布。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[Releases](https://github.com/PaddlePaddle/ERNIE/releases) 与 [站点 sitemap](https://ernie.baidu.com/sitemap-0.xml)。 | 受阻 | 只可见后到或其他版本，未复原历史当日日档。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)、[作者仓库](https://github.com/XiaomiMiMo/MiMo) 定位 2025 首代公开。 | 不适用 | 无。 |
| SRC-MINIMAX | 现代 [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog) 与中英文新闻 p9/10；定点 [Video-01](https://www.minimax.io/news/video-01) 作者首告为 08-31。 | 受阻 | 旧目录段不能覆盖 09-11，具名工件日期分别记。 |
| SRC-ARXIV | [原榜回放](https://web.archive.org/web/20240911015727id_/https://arxiv.org/list/cs/new) 内页确认 Wednesday 11 September，计数 355/62/243；按登记主题定点扫描并按身份排重。 | 已检查 | 对公开原榜中具名时窗、登记和版本差分据实际材料判断。 |
| SRC-OPENREVIEW | 本窗选稿由作者、原档或真实交付工件证明。没有因旧会议信号额外需要已停止的身份。 | 未触发 | 已有用户与站点验证停点保持。 |
| 表外：[Mistral Pixtral](https://x.com/MistralAI/status/1833758285167722836) | 作者首个 09-11 工件入口、[精确包](https://pypi.org/pypi/mistral-common/1.4.0/json)、[GitHub 公开变化](https://github.com/mistralai/mistral-common/releases/tag/v1.4.0)，以及厂商后到产品说明。 | 已检查 | 实现以实际 wheel 的文件与哈希为准，不把权重持有当运行验证。 |
| 表外：[DAC 2024 / DGIST](https://scholar.dgist.ac.kr/handle/20.500.11750/57857) | 由 09-11 arXiv New #25 定点比对 OPAL 原文身份，机构稿 DOI 和 06-25 发布角色。 | 已检查 | 同机制的 arXiv 登记不重复。 |

[精确来源与停止记录](../_sources/daily-20240912/SOURCE_NOTES.md) · [初筛、版本和处置](../_sources/daily-20240912/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Pixtral 12B 初次公开的图像输入工件](https://pypi.org/project/mistral-common/1.4.0/) | 2024-09-11 | 引入可变网格的 patch 与行边界接口，让交错图文请求交接给同家族模型。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FLoRA：异构 rank 的成对拼接聚合](https://arxiv.org/html/2409.05976v1) | 2024-09-11 | 用各端成对因子保持完整增量的加权和，误差与通信增长有不同来源。 3 + 2 + 2 = 7 | 深入完成 | 整合 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#联邦与个性化先定义聚合对象再核通信) |
| [Ferret：全参数本地更新与随机投影传输](https://arxiv.org/html/2409.06277v1) | 2024-09-11 | 本地用一阶更新，传共享可复算的随机投影坐标以近似重建权重增量。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MIG 推理放置的可行重排](https://arxiv.org/html/2409.06646v1) | 2024-09-11 | 把合法起点、迁移临时副本和即时/未来可用显卡当分开的约束。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [LLaMA-Omni：文字隐状态和语音解码并行消费](https://arxiv.org/html/2409.06666v1) | 2024-09-11 | 把语音输出接在增量语义状态上，不等待完整回复文本才送语音生成。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Dolce：长上下文中的检索覆盖与整体评分](https://arxiv.org/html/2409.06338v1) | 2024-09-11 | 改变采样片段及位置来对照局部可找与整篇必要证据。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AIG：奖励调优后的去噪阶段控制](https://arxiv.org/html/2409.06493v1) | 2024-09-11 | 让早期采样保留原先验的覆盖，后期更多消费调优分数并单独报告取舍。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [USCD：用 token 分布门限选择何时做代码对比解码](https://arxiv.org/html/2409.05923v1) | 2024-09-11 | 将普通解码与移去示例的对比支路按步分流，减少对确定位置的扰动。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [LFR：阶段性重采样低置信的训练数据](https://arxiv.org/html/2409.06131v1) | 2024-09-11 | 让当前模型困难程度改变数据重复率，再插入整集回看以限制永久偏移。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [GenieRedux：行为覆盖改变互动训练数据](https://arxiv.org/html/2409.06445v1) | 2024-09-11 | 以训练过的探索器改变场景和动作的采样半径，并比较随机数据的互动质量。 2 + 2 + 1 = 5 | 深入完成 | 仅报告 |
| [E2LLM：将长文档表示的消费接口前移](https://arxiv.org/html/2409.06679v1) | 2024-09-11 | 长上下文按块经外部 encoder 和 adapter 编成较短表示，再供 LM 问答和生成。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Alt-MoE：交替选择跨模态对齐的方向和参数](https://arxiv.org/html/2409.05929v1) | 2024-09-11 | 将两个方向的预测与对比目标错开，各步仅更新相关参数。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [RPP：逐层替换 Q、K、V 的独立提示](https://arxiv.org/html/2409.06166v1) | 2024-09-11 | 比较同参数预算下的共享与分开提示，识别少量可训量之外的接口差异。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [条件扩散的似然与语义相符性可以分离](https://arxiv.org/html/2409.06364v1) | 2024-09-11 | 用重打分和分辨率/引导对照检验似然能否替代条件一致性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SaRA：分开稀疏可训坐标与实际存梯度的对象](https://arxiv.org/html/2409.06633v1) | 2024-09-11 | 在选定的小幅值参数上训练，约束更新的有效秩，用索引 scatter 回填，只为较短的可训练叶向量保留梯度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ClarQ-LLM：评价交互者何时问到所需条件](https://arxiv.org/html/2409.06097v1) | 2024-09-11 | 保留任务信息的依赖顺序，拆分任务所需信息覆盖和多问的代价。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [G3PT：先改变三维 token 预算再比较生成方式](https://arxiv.org/html/2409.06322v1) | 2024-09-11 | 查询式多尺度 tokenizer 将 3D 表示编码给逐尺度自回归生成，另核离散表示的重建上限。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [vTrain v2：训练规划的单迭代实机再验证](https://arxiv.org/html/2312.12391v2) | 2024-09-11 | 新增对预测筛出的并行计划的实机单迭代对照，并指出跨节点模型缺失项。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LongCite v3：纠正同表的模型比较集合](https://arxiv.org/html/2409.02897v3) | 2024-09-11 | 修订一张引用/常规回答的对照表及其中一处文字归属。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LD-DPO：只折减成对响应超过共同长度的后缀](https://arxiv.org/html/2409.06411v1) | 2024-09-11 | 按每对响应的共同 token 数保留等权前段，单独折减长侧的余下 logprob。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GDPO：将近并列偏好转成小更新而非强制两边平衡](https://arxiv.org/html/2409.06691v1) | 2024-09-11 | 同样的软标签可改变预测要拟合的目标，也可主要改变这一对的优化压力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HEM-LLM：把视频段内记忆和跨段注入分别限额](https://arxiv.org/html/2409.06299v1) | 2024-09-11 | 把相邻帧变化用来分段，让当前片段可消费压缩的早先片段状态。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [DemoStart：让模拟重置状态随当前能力移动](https://arxiv.org/html/2409.06613v1) | 2024-09-11 | 用示范的中间状态初始化教学任务，排除同一起点全成或全败的采样，再另行蒸馏可部署观察。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [随机化示例能检验主观任务 CoT 的先验依赖](https://arxiv.org/html/2409.06173v1) | 2024-09-11 | 分别打乱解释、标签和两者，比较预测相似性与原任务表现。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [VITA v2：扩充图文能力的实测比较范围](https://arxiv.org/html/2408.05211v2) | 2024-09-11 | 把同一互动模型的评估由四项扩到十项，同时限制用单一任务推论视频与音频能力。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Pixtral 12B 初次公开的图像输入工件](https://pypi.org/project/mistral-common/1.4.0/)

2024-09-11 北京时间 06:20:09 [PyPI 精确 1.4.0](https://pypi.org/pypi/mistral-common/1.4.0/json)的 wheel SHA `5e2a13a039e2…`。实际 `protocol/instruct/messages.py` 将文本、图像、图像 URL 划为三种输入 chunk；`tokens/tokenizers/multimodal.py::ImageEncoder` 按最长边裁定尺寸与 patch 网格，bicubic 重采样到网格尺寸，每行放 `[IMG_BREAK]`、最后为 `[IMG_END]`，同时交付图像张量。这允许非固定方格，不能写成原图像素不缩放。14:43 的[Mistral 作者发布](https://x.com/MistralAI/status/1833758285167722836)提供初期权重入口。[同期镜像 params](https://huggingface.co/mistral-community/pixtral-12b-240910/raw/8cf47743bcd7478da2c620806663344567268930/params.json)的 MD5 `68b39355a7b14a7d653292dab340a0be` 与发布包清单相符，也与 [后到作者的相同配置](https://huggingface.co/mistralai/Pixtral-12B-2409/raw/a9da202d8e3192195835f077c43435c8b22545ab/params.json)逐字节相同。wheel 与默认读到同名 tag 源路径的可见文件不同，应用接口以实际安装工件为准。没有下载权重或运行模型，09-17 平台与作者评测另有日期，不倒填。本窗记录工件兼容与实现路径，局部参数不扩写为通用几何机制或性能比较。

### [FLoRA：异构 rank 的成对拼接聚合](https://arxiv.org/html/2409.05976v1)

§3.1–3.2 Eqs.10–12 将客户端各 B 横拼、A 竖拼，数据份额仅乘一侧，得到同层、同基座下的加权乘积和。广播因子后，本端应用全局增量并为下一轮重置本地因子。由该等式不能证明训练达到 FedAvg 的完整轨迹或隐私保护，拼接全局形状按参与 rank 之和增长。§4 的同 rank 与异构模拟分开，§5 Figure 6 和 Appendix C 说明广播额外载荷，初始权重下发也独立计。Ch30 在既有服务端逐条重建再 SVD 分支之后加入同一坐标下可采用的精确拼接分支，保留原低秩约束与可验证截断。

### [Ferret：全参数本地更新与随机投影传输](https://arxiv.org/html/2409.06277v1)

§3 Algorithm 1 和 Eqs.6–8 的参与方各选随机种子及较短坐标；接收者重建同一随机基再分块近似求更新，避免对大 Gram 直接求逆。它不是零阶训练，也不保证逐轮完整更新无误。§4.1 的随机条件、§5 Table 3 的传参量和本地/聚合计时分别读。参与方从同版模型、同序块和可复现生成器出发是协议前提，压缩收益须付再生及乘法，不推断隐私或真实网络费用。与精确 LoRA 因子聚合是两种对象，本窗报告保持实验范围。

### [MIG 推理放置的可行重排](https://arxiv.org/html/2409.06646v1)

§2 A100 例和 §3–4 的合法 profile 起点决定能否放置；两路线解初始放置、压紧与重新配置。§5.1–5.2 以随机合成请求和初始占用比较 MIP/规则与 first-fit 等，MIP 有时需要更多串行迁移步骤。作者设定无中断复制及可忽略不可用时长，有时还需中转空位，所以最终布局优化不是精确真实执行时序、迁移 SLO 或显存/QPS 外推。Ch63 已分 profile/起点与内容回填、双驻留、迁移代价，本稿保留该约束模型的规模和对照条件。

### [LLaMA-Omni：文字隐状态和语音解码并行消费](https://arxiv.org/html/2409.06666v1)

§2.3–2.6 Algorithm 1 让语言模型先处理经语音适配器压缩的输入，用逐 token 隐状态并行驱动因果 speech decoder；unit 流需攒到声码器的块才交付音频。§4 的输入末到首次音频评价区分已给语音的历史、启动延迟与输出质量，结果随音频 chunk 与硬件配置。底座为 Llama-3.1-8B-Instruct，训练两阶段。该受测单轮音频接口不授权全双工、随时插话、状态持续或生产时延承诺。

### [Dolce：长上下文中的检索覆盖与整体评分](https://arxiv.org/html/2409.06338v1)

§3.1–3.4 将文档片段采样受控变化与答对/部分得分的观测似然分开，模型参数是给定数据和评分条件下的拟合。§4 的合成正控与 §5 的数据及真实任务结果形成不同证据，位置域、可抽取表示和 evaluator 都可能影响所估的证据长度。不能用拟合长度直接断言模型认知过程已识别，也不能把一类读出切片不敏感解释为无须长输入。

### [AIG：奖励调优后的去噪阶段控制](https://arxiv.org/html/2409.06493v1)

§3.2–3.3 Eqs.10–11 在推理时按噪声阶段插值 base 与 DRaFT 的 score，早期偏 base、后期偏奖励模型。它是对分阶段边际 score 的构造，不是证明沿近似 ODE 采样必得目标联合分布。§4 Figures 4–6 分开 PickScore 等奖励、以参考分布衡量的多样性及有限人评，两个模型规格和调优代价都留原条件。不能为未测 prompt 的真实多样性、普遍稳定或可免第二路评分签结论。

### [USCD：用 token 分布门限选择何时做代码对比解码](https://arxiv.org/html/2409.05923v1)

§2 Eqs.2–4 以词表概率分散度对常规 prompt 打门，低分散位置用移去输入输出示例的分支作对比，并对候选另设约束。§3 对 HumanEval、MBPP、MultiPL-E 比较 pass@k，权重和门限敏感。在给定 A100 配置与代码生成测试的结果不能当概率校准、语法完整证明或免费第二份前向。只采用良性公开评测和解码成本，退阈值证据不外推成自动纠错。

### [LFR：阶段性重采样低置信的训练数据](https://arxiv.org/html/2409.06131v1)

§3–4 Algorithm 1 用当前 GPT-2 的 block perplexity 选择重点采样的数据，定期重新放回全量并重估，以免第一次分数永久控制训练。§5 的随机同预算、不同规模和采样比例对照仅支持该 OpenWebText 与预训练时长，弱难例、罕例、新语料和数据匹配须分开。记录额外评分、采样和回看预算，局部训练曲线不证明通用能力或现代大语料最优次序。

### [GenieRedux：行为覆盖改变互动训练数据](https://arxiv.org/html/2409.06445v1)

作者在良性 2D 游戏模拟器替换采集行为，不改变评测时控件的身份。Tables 1–3、Figs. 3–4 区分轨迹随机/已训练及预测器变体，预测远期和首步因运动证据不足退步。正文对照段括号把 `-Base` 和 `-TA` 反写。按定义与 Table 3 表注，Diverse Test Set 的 `-Base` 随机与 `-TA` 训练采集的 GenieRedux-G FID 分别为 22.59/12.75，ΔtPSNR 为 0.81/1.09；限该表标注口径。数据探索不是证明自然场景理解、抽取真实物理或开放世界自主行动。

### [E2LLM：将长文档表示的消费接口前移](https://arxiv.org/html/2409.06679v1)

§§3.1–3.2 先对长输入分别编码并对齐 LM 可消费的向量，训练同时含长文理解与问答/生成目标；§4 Tables 2–3、Fig. 3 将性能、运行时间与显存分别列出，并拆 connector/训练目标。下游质量有切片差异，较短 LM token 序列仍需 encoder、装配与校验。原对照不能证明压缩后任意位置细节可恢复、端到端长文共享缓存成立或对其他窗口形状无代价。

### [Alt-MoE：交替选择跨模态对齐的方向和参数](https://arxiv.org/html/2409.05929v1)

§§3.2、4.2 Eqs.3–5、8–9 用单模态编码表示与可训练任务/模态标记，分方向选择预测和对比分支。Table 2 在相同 Qwen 与 DINO 配置下比较预测和联合目标，Table 3 另比较交替与不交替、MoE 与 MLP。相关对照是 COCO 检索，当时为进行中的预印本，作者未提供视频联合验证。这些局部结果既不识别所有多模态目标的最优调度，也不把检索准确率换成推理吞吐。

### [RPP：逐层替换 Q、K、V 的独立提示](https://arxiv.org/html/2409.06166v1)

§§3.3–3.4 在冻结的学生编码器中替换各层 prompt，ViT 的图文双塔均可用，ResNet 实验仅文本塔，教师采样类概率作软监督。§4.2 Table 5 给共享 prompt 三倍 token 后使参数量匹配，拆分 Q/K/V 的 21K-val 24.9%，共享 23.3%，zero-shot 65.92% 对 64.82%；与只训一层的对照另列。额外 FLOPs、样本监督目标和分类任务仍需同报，不能推广到开放式 VLM 或把容量解释当独立因果证明。

### [条件扩散的似然与语义相符性可以分离](https://arxiv.org/html/2409.06364v1)

§3 Eqs.11–12 用概率流 ODE 与随机迹估计有限数值下的模型密度。Grad-TTS 的条件经过文本 encoder，§4.1 Table 2 用该模型密度替换 n-best 声学评分，两受测 ASR 的 WER 均变差；Table 3 中 Euler 重建的 BPD 较低但语音可懂性退步。§4.2 Tables 4–6 将 SDXL 的引导、重建、尺寸及对象辨别分开。受测密度、真条件匹配和感知质量属于不同验证目标；不能从该估计确认真实语义条件概率、普遍数值不变性或全部导引配置的正确性。

### [SaRA：分开稀疏可训坐标与实际存梯度的对象](https://arxiv.org/html/2409.06633v1)

§§4.1–4.4 先从原权重选择小幅值坐标，按阶段重选可训 mask，核范数是软约束。构造完整前向权重仍有代价，但可训坐标用单独叶张量，避免把整矩阵作为参数长期留梯度。§5.5 Fig.5 仅为 SD 2.0 和 A100 80GB 上已测 batch，§5.6 Table 3 分析 mask、渐进选择及约束。不能把核范数损失称为精确 rank 上限，也不能按可训参数比例推导峰值显存、墙钟或任意扩散迁移保真。

### [ClarQ-LLM：评价交互者何时问到所需条件](https://arxiv.org/html/2409.06097v1)

§§III–V 用树描述各节点的可提供事实及依赖，模拟提供方在事实型回应保留原人工文本，其他回复可生成但不得计作给定事实。分别量测覆盖成功、提问次数差和问题长度；§VI Tables I–III 分开人与模型的提供方、学生及模型发问方、语言和交互模式。模型可能把未解决条件藏进总结或忽略未获得的回答。这个受控模拟不能解读为已经识别真实用户意图，提供方对话规则和自动判分仍影响上限。

### [G3PT：先改变三维 token 预算再比较生成方式](https://arxiv.org/html/2409.06322v1)

§§3–4 用多尺度查询提取不同粒度的 triplane，先刻画表示重建，再做逐尺度生成。Table 2 比较离散和连续表示的重建，Table 3 固定码本比较 token 数、另固定 token 预算比较码本大小；生成指标是另一组实验。不能把几何 tokenizer 表内改善当真实物体重建或任意分辨率无额外解码费用。

### [vTrain v2：训练规划的单迭代实机再验证](https://arxiv.org/html/2312.12391v2)

[v1](https://arxiv.org/html/2312.12391v1) 已有 116 点宽泛单迭代对照和 MT-NLG 数千 GPU 规划案例。原榜 R483 的 v2 在 §V-A Table II 新增以 3.6B、18.4B、39.1B 三个规模分别配 64、256、512 个 A100 比较作者筛出的方案与版本内基线，报告实测迭代时长；数千卡及费用仍属于模拟估计。§IV 新明确简化链路表达省略同步拖尾、NCCL 启动与共享网络竞争等，属于解释性假设。实验不能确认记录到的误差由任何单项造成，也不能代替规模化收敛或集群价格实测。

### [LongCite v3：纠正同表的模型比较集合](https://arxiv.org/html/2409.02897v3)

相对于 [v2](https://arxiv.org/html/2409.02897v2)，原榜 R598 的 v3 §2.4 Table 3 移除 Claude-3.5-sonnet 在 C/CLQA/CR 的整行，并将正文举例的约 220 平均引用长度改归 GPT-4o，保留两处变更的具体范围。其他表和正文仍有 Claude 的记录；不因此移掉全篇证据、宣布重新跑分或泛化引文得分。[09-06 v1](../06/README.md#4-证据与知识整合) 的句级监督机制与贡献评分保持原归属。

### [LD-DPO：只折减成对响应超过共同长度的后缀](https://arxiv.org/html/2409.06411v1)

§3.2 Eq.12 与 Appendix A.2 把每边前 min(len) token 的 logprob 保持全权重，超过共同长度的后段乘 α。短长两段按长度分而非语义判别，长段可能仍是必要内容。§5 Tables 2–3 区分模型基座、长短方向、长度控制评分与实际长度，单边仅覆盖被选为该边的长样本；Fig.5 在 β 固定的单模型对照下对 α 非单调。只保可测的长度权重与代价，不认定已识别人类长度偏好或真实质量。

### [GDPO：将近并列偏好转成小更新而非强制两边平衡](https://arxiv.org/html/2409.06691v1)

§§3.1–3.2 Eqs.11、14–15 和 Table 1 的 GDPO 把 (2p−1) 放进 reference 相对 margin，改变单对梯度；p=0.5 时该对梯度为零，损失常数为 log 2。cDPO 的对应梯度因子为 p−预测概率，仍可能更新，不代表相同输出分布。§§4–5 的软标签来自 PaLM 模拟，比较标签分类与独立生成的结果且有方法依赖；受测模型、数据和评估器之外不认定真实人群并列或更可靠。机构 09-26 页是同家族后到介绍。

### [HEM-LLM：把视频段内记忆和跨段注入分别限额](https://arxiv.org/html/2409.06299v1)

方法 Fig.1、Eqs.1–7 用相邻帧相似度择给定数量的切点，由局部 Q-Former 处理段内 token，压缩跨段状态再参与后续查询；各段结果再拼给 LLM。Breakfast Table 5 分别加局部、全局、切段，Fig.2 的四段只在扫过的 2–6 段设置最好；Table 6 甚至是 RGB 平均池化所设切点最好。现有证据支持该接口比较，不保证真实事件切点、完整长程记忆或通用在线增益。

### [DemoStart：让模拟重置状态随当前能力移动](https://arxiv.org/html/2409.06613v1)

§III-A 在可重置模拟器保存中间状态；同一开始状态多次 rollout 用 success 方差过滤，这会丢弃大量数据。§III-B 将模拟精确状态策略蒸馏到摄像及本体观测的学生。§V Tables I–IV 区分模拟课程、真实操作和视角消融；真机插接比模拟慢，视角减少可令真机退步而模拟接近。保留原演示及仿真转移成本，不从一次成功等同动作安全、开放环境泛化或任意视角可靠。09-12 作者博客另属下一窗。

### [随机化示例能检验主观任务 CoT 的先验依赖](https://arxiv.org/html/2409.06173v1)

§§3–5 将 p(x,y)p(r)、p(x,r)p(y) 和三者独立取样分开，固定各轮选例与标签方案；在部分较大模型上，原 CoT 预测与随机化解释的预测更接近，手审仍可认为文字连贯。MFRC/GoEmotions 各 100 样本、三个 seed 及不同上下文示例数限制比较；连贯性人工标注也不等于正确性。这里只支持加入打乱对照的诊断，不据此否定客观推理任务的 CoT。

### [VITA v2：扩充图文能力的实测比较范围](https://arxiv.org/html/2408.05211v2)

原榜 R572 的 [v1](https://arxiv.org/html/2408.05211v1) 已有图文语音接口、双工部署和四个基准。v2 的评测段和 Fig.5 改用十个基准，新增 MMBench、MMStar、MMMU、MathVista、AI2D 与 MMVet；Video-MME 原来就有、仍是这一组唯一视频基准。两版差额没有证实新模型实现、上线或交互时延；图文成绩不替代视频、语音与真实双工实测，也保留作者对图像专用系统与视频专用系统分别比较的边界。

## 5. 缺口与下一步

**本窗终态保留项。** 以下各项不用于正面证据、Books 或无遗漏断言。取得各自原件或授权时按 §2 定点重开。

- **机构旧日档。** OpenAI、Anthropic、Google、FAIR、智谱、Seed、ERNIE 和 MiniMax 的缺口分别见 §2。需要目标日的有界一方历史目录、可信原站快照或具名 exact 工件。新材料只恢复该行和受影响结论。
- **Kimi 联网搜索。** [作者月度条](https://platform.moonshot.cn/docs/changelog)仅给 2024 年 9 月阶段；先前独立核查的介绍页面曾触发环境验证，保留停点。需要精确日期化作者公告或同期接口工件，得到材料后只复核该发布事件。
- **用户停止。** 腾讯混元全源、已识别同身份及既停 OpenReview 身份保持停查，用户明确恢复并且原入口可读才复开。

**窗外接续。** [NotebookLM Audio Overviews](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)原字段 `datePublished=2024-09-11T16:00:00+00:00`，北京时间 09-12 00:00，应交 09-13 Daily 按同期接口、延迟/真实性范围判断。Google 推出的美东或美西日期标签不能覆盖时刻字段。OpenAI o1、智谱 09-12 产品页同样按实际后继日期和原事件角色处理。[DeepMind 机器手博客](https://deepmind.google/blog/advances-in-robot-dexterity/)的 DemoStart 与本日报论文同家族，后继日期只审博客实有差额；ALOHA Unleashed 另核自身日期。Pixtral 的后到 09-17 API/Le Chat 与后来的技术报告不用于本日报的当日上线与定量结论。

## 6. 复核

复核者：Codex 主会话（非作者），Codex `week_acceptance`（非作者，25 项完整复核）。

结论：通过

复核当期资料和停止位置，核对 355／62／243 原榜及源主题边界。独立核读全部 24 个精确论文版本、3 份必要前版和 Pixtral 完整 wheel（SHA-256 `5e2a13a039e2f4b25c3cef66a7b1ca3deabb2af04250ecf2a9ae9c18215eaec3`）。纠正了 E2LLM 的分块编码路径、SaRA 的索引回填与短叶向量，以及 GenieRedux 标签冲突按深入处理。vTrain 的实机单迭代配置、LongCite 表中模型归属和 VITA 比较人口按相邻精确版本区别。

排除按来源和理由分层抽核。对照了 Anthropic 近邻回放、FAIR 日期切片和 Seed 历史目录缺口，核 OPAL 的既有 DAC 原件、#143 PIM-MMU 的硬件范围、#264 的对照范围、R607 的非实质增量和 R628 MemoRAG 的次窗派生差额纠正。生医范围外与可操作攻击类只检查处置和身份，不从宽入口逐项复审。

FLoRA 由主会话实际写前与写后读 §3.1–3.2 Eqs.10–12、Ch30 新段及联邦聚合的两侧论证。写前快照和保存结果只差新增一段与来源标记，Git index 对象保持 `2837561e770a267c49b6b16a90b32468d7e941cb`。MIG 与 Ch63 的既有容量、空位与迁移门槛衔接通过。V3、相关 Markdown 内链和 Git diff 空白检查均通过。
