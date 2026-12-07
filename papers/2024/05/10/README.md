# Daily Research — 2024-05-10

**规范：** V3
**窗口：** 2024-05-09 ～ 2024-05-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:22:58+08:00

## 1. 结论

YOCO 的共享全局 K/V 由训练好的单一位置边界产生，因此早段提示可在形成状态后退出，最后提示位置和后续 Decode 仍执行完整路径。这个训练图的阶段约束已进入 Ch43。Imagine Flash 区分学生访问的状态、teacher 目标时点和首步采样修正。THRONE 则显示自由描述与定向对象问答的混错风险，完整图像/对象评估给出另一种性能排序口径。OpenAI 初版 Model Spec 于本窗已可读，定义了行为优先关系，证据角色是规范发布。

同期原榜的 561 条是 New、Cross 与 Replacement 的宽发现面。正文保留 37 个材料家族，其中 8 个是重要论文修订，完成 16 项深入和 21 项标准审阅。Books 有 1 项整合、4 项已有覆盖和 32 项仅报告。§5 留存无法证实的历史覆盖与用户停止边界。独立终验通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 05-08 05:54Z 回放](https://web.archive.org/web/20240508055459id_/https://openai.com/research)与[官方 RSS](https://openai.com/news/rss.xml)；Model Spec [同期公告](https://web.archive.org/web/20240508171303id_/https://openai.com/index/introducing-the-model-spec)和[原文回放](https://web.archive.org/web/20240508171311id_/https://cdn.openai.com/spec/model-spec-2024-05-08.html)。补 [SDK v1.27.0](https://github.com/openai/openai-python/releases/tag/v1.27.0) 及 [PyPI](https://pypi.org/pypi/openai/1.27.0/)。 | 已检查 | 早门户快照只作近邻。Model Spec 的原发和原文均在北京时间 05-09。SDK 另槽按确切发货时间，新增文件 purpose 枚举。 |
| SRC-ANTHROPIC | [当窗 Research 05-08 23:44Z 回放](https://web.archive.org/web/20240508234405id_/https://www.anthropic.com/research)读标题到既有 05-01 条目和早期目录，[News](https://www.anthropic.com/news)历史列表及 [SDK](https://pypi.org/pypi/anthropic/json) 目标 UTC 片。 | 已检查 | News 近邻既有 05-01 Team/iOS 与后到产品，SDK 本窗无版本。同期目录和可核命中内未发现独立技术发布。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)、[p5](https://deepmind.google/research/publications/page/5/)夹 05-08/05-28 和 05-07/04-05。[Blog p9](https://deepmind.google/blog/page/9/) 05–06 月及 [ICLR 原告](https://deepmind.google/blog/google-deepmind-at-iclr-2024/)。[Research 2024](https://research.google/pubs/?category=2024) 730 条按相关主题浏览 p1–5 及具名源，另核 [Gemini](https://ai.google.dev/gemini-api/docs/changelog) 和 [Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 当期条目。 | 受阻 | DeepMind 目录日期有出版/归档角色，未恢复 Google Research 当期历史日级完整产出。AlphaFold 3 范围外，Gemini 05-10 日标不能搬入本窗。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[当窗 Research 回放](https://web.archive.org/web/20240509002121id_/https://ai.meta.com/research/)实见 6 个精选，[Blog 同时回放](https://web.archive.org/web/20240509002121id_/https://ai.meta.com/blog/)及[工程 05 月索引](https://engineering.fb.com/2024/05/)，Llama3/Cookbook 目标日前后提交与具名 PR。 | 受阻 | 同期 Blog 的 RadOnc-GPT 是临床应用。#487 为较早改动的主分支归档，#492 开放已跨日。精选页恢复，完整 FAIR 历史日清单仍缺。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 内 04-25 → 05-11 夹住本窗。[Qwen1.5 历史路由](https://github.com/QwenLM/Qwen1.5)现落 Qwen3，定点查目标时段提交并保原博客。 | 已检查 | 博客可见范围无当日新项。04-25 是 Qwen1.5-110B，05-11 18:10 是 Qwen-Max-0428。仓名迁移和无可见提交不替代原模型发布。 |
| SRC-DEEPSEEK | [API 更新日志](https://api-docs.deepseek.com/updates/)回落至 05-17。[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder)目标提交，arXiv Replacement 与 [公开 push 对时](https://data.gharchive.org/2024-05-09-6.json.gz)。 | 已检查 | DeepSeek-V2 先前发布同族，05-09 的原榜修订、README 工件各审具体差额。 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog)可见 2024 日条最早 06-28，[组织](https://github.com/MoonshotAI)及[05-10 02:36Z 旧站回放](https://web.archive.org/web/20240510023631id_/https://www.moonshot.cn/)，查链接与正文。 | 受阻 | 最接近回放仅前端壳，现代 API 变更与组织主页均不能证明 05-09 研究/产品首公开清单。 |
| SRC-TENCENT-HUNYUAN | 按来源访问停止要求，保留整组来源行。本次没有请求该源与已识别的同身份材料。 | 受阻 | 需用户明确恢复授权或提供允许处理的原件才定点恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当前首屏及 nextPage:2/hasMore:true，[发布说明](https://docs.z.ai/release-notes/new-released)、[组织](https://github.com/zai-org)，[ChatGLM3](https://github.com/zai-org/ChatGLM3)、[CogVLM](https://github.com/zai-org/CogVLM)目标切片和具名 patch。 | 受阻 | 2024-05-07～11 的 Research 同站 CDX 未返回回放，今目录不能闭历史。ChatGLM3 #1201 的初始公开、PR 与主分支由公开事件确定为前日 05-08，已定点交接。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)与官方 2024 数据入口 article_type=1/2 页标 0/20/40/60。检查 publication 字段和可读结果，论文 19/18/10/0，Blog 2/0/0/0。 | 受阻 | 返回论文 47/总数52、Blog 2/总数31，已返回页的日期不补未返回段。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[文心千帆时序](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[ERNIE](https://github.com/PaddlePaddle/ERNIE)目标提交与 [erniebot SDK](https://pypi.org/pypi/erniebot/json)。历史 CDX 按 05-08～11。 | 受阻 | 05-09 批量预测改称批量推理，ERNIE 3.5/4.0 的 8K 默认服务切至 0329，另有 Functions-8K 文档。未披露 wire path 变化、推理实现或复测。原机构 Blog 历史日段未恢复。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)和 [首代 MiMo 项目](https://github.com/XiaomiMiMo/MiMo)回溯项目初始树与队列。 | 不适用 | 首代公开项目属于 2025-04，本窗早于此固定来源。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、?page=8、[双语 News](https://www.minimax.io/news) p1–4、[组织](https://github.com/MiniMax-AI)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)，中文旧域 CDX 查 05-08～11。 | 受阻 | 返回的现代标题集未实际翻到目标日，?page 未推进旧稿。无本窗可核技术正文。 |
| SRC-ARXIV | [同期 cs/new 原榜](https://web.archive.org/web/20240509044922id_/https://arxiv.org/list/cs/new) 三栏共 308/32/221，主题相关的分类发现面 222/24/151。逐栏核题名/相关摘要和具名版本，DataCite 目标 UTC registered 725 项一页，OAI 单页 324 条仅作辅证，两侧原榜复核日期。 | 已检查 | 宽列表用于有界发现，同家族跨列去重。已确认修订只用本窗版本，旧稿与排除项见旁证。 |
| 表外：[Microsoft](https://www.microsoft.com/en-us/research/publication/you-only-cache-once-decoder-decoder-architectures-for-language-models/) | YOCO 原条目、通向 arXiv/DBLP 的论文链接、[代码目录历史](https://github.com/microsoft/unilm/commits/master/YOCO/)、早期同 URL 回放索引查至本日。 | 已检查 | 只确认窗口 arXiv 精确 v1。目录书目时间和代码作者/提交时间未证明较早同稿公开。 |
| 补检：[会议出版方](https://cmsworkshops.com/ICASSP2024/papers/accepted_papers.php) | 只追本窗 N2 的 ICASSP 2024 [DOI](https://doi.org/10.1109/ICASSP48485.2024.10447479)及 N86 [CVPR 2024 同族](https://openaccess.thecvf.com/content/CVPR2024/html/Yu_Exploring_Vision_Transformers_for_3D_Human_Motion-Language_Models_with_Motion_CVPR_2024_paper.html)。 | 已检查 | N2 既有同核，N86 是六月正式发表，保留本日相应精确原件。 |

[来源、原榜和筛选依据](../_sources/daily-20240510/SOURCE_EVIDENCE.md) · [候选原件及修订对照](../_sources/daily-20240510/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Model Spec 首次公开稿（2024-05-08 美国公告）](https://cdn.openai.com/spec/model-spec-2024-05-08.html) | 2024-05-09 | 把冲突指令、无权威数据与默认行为的模型期望分开表达，避免把规范本身当执行授权。2+2+2=6 | 深入完成 | 已有覆盖 · AGENT-PROMPT · [结构化接口](../../../../books/part-07-agent/74-prompt.md#从字符串到结构化接口) |
| [DeepSeek-V2：Transformers 部署样例的兼容更正](https://github.com/deepseek-ai/DeepSeek-V2/commit/cbd18b1e479e1469ce902a6dac6d1bbe67bb3a52) | 2024-05-09 | DeepSeek-V2 README 修改 Base 和 Chat 的分配与注意力选项，固定原样例的更窄兼容路径。1+2+1=4 | 深入完成 | 仅报告 · 既有模型部署样例的正确性边界 |
| [PoPE: Legendre Orthogonal Polynomials Based Position Encoding for Large Language Models (2405.04585v1)](https://arxiv.org/html/2405.04585v1) | 2024-05-09 | 改变位置基底可能修正高频坐标的数值行为，但要按模型和训练预算验证。2+1+2=5 | 标准完成 | 仅报告 · 小型双语任务的表示与收敛边界 |
| [Language Modeling Using Tensor Trains (2405.04590v1)](https://arxiv.org/html/2405.04590v1) | 2024-05-09 | 将序列概率的显式指数空间与可递推的低秩参数化分开，比较秩而非只比较宽度。2+1+2=5 | 标准完成 | 仅报告 · 小规模递推语言模型的张量参数化 |
| [Towards a Theoretical Understanding of the 'Reversal Curse' via Training Dynamics (2405.04669v1)](https://arxiv.org/html/2405.04669v1) | 2024-05-09 | 正向关联的低训练损失与未见反向问法的条件概率可以分开，显式给中间链改变可用证据。2+2+2=6 | 深入完成 | 仅报告 · 合成训练动力学给适用边界 |
| [Robust Implementation of Retrieval-Augmented Generation on Edge-based Computing-in-Memory Architectures (2405.04700v1)](https://arxiv.org/html/2405.04700v1) | 2024-05-09 | 近存储内积的收益必须与 embedding 对器件噪声的耐受、检索排名和最终回答分账。2+2+2=6 | 标准完成 | 仅报告 · 设备误差下的检索可靠性估计 |
| [LLMs Can Patch Up Missing Relevance Judgments in Evaluation (2405.04727v1)](https://arxiv.org/html/2405.04727v1) | 2024-05-09 | 未标注当成不相关会偏置比较，以模型补标时必须重新验证排名与独立真值。2+2+2=6 | 标准完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [缺失与分母](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#缺失重复评分与目标统计量共同决定分母) |
| [Exploring Vision Transformers for 3D Human Motion-Language Models with Motion Patches (2405.04771v1)](https://arxiv.org/html/2405.04771v1) | 2024-05-09 | 对齐部位与时间采样的 patch 能使图像预训练进入动作编码，并可用二因素对照区分预训练与输入结构。2+2+2=6 | 标准完成 | 仅报告 · 跨骨架运动表示与预训练迁移的有限对照 |
| [Zero-shot LLM-guided Counterfactual Generation for Text (2405.04793v1)](https://arxiv.org/html/2405.04793v1) | 2024-05-09 | 比较生成的反事实须区分目标标签确实翻转、改写接近原句和实际模型响应。2+1+2=5 | 标准完成 | 仅报告 · 反事实生成与有效性的条件 |
| [Variational Schr\"odinger Diffusion Models (2405.04795v1)](https://arxiv.org/html/2405.04795v1) | 2024-05-09 | 以局部线性近似替代每批模拟前向轨迹，要把估计器收敛与全局最优输运分开。2+2+2=6 | 标准完成 | 仅报告 · 近似最优输运的受限训练分支 |
| [From LLMs to Actions: Latent Codes as Bridges in Hierarchical Robot Control (2405.04798v1)](https://arxiv.org/html/2405.04798v1) | 2024-05-09 | 让高层模型产生 learned latent 供原低层策略消费，免去部分字符串协议但损失可直接审计性。2+2+2=6 | 标准完成 | 仅报告 · 受控仿真中的层间接口 |
| [FlexEControl: Flexible and Efficient Multimodal Control for Text-to-Image Generation (2405.04834v1)](https://arxiv.org/html/2405.04834v1) | 2024-05-09 | 同一条件通道的多输入与不同模态之间的融合应分开验证，压缩适配器也有控制代价。2+2+2=6 | 标准完成 | 仅报告 · 同质与异质条件的局部适配 |
| [VisionGraph: Leveraging Large Multimodal Models for Graph Theory Problems in Visual Context (2405.04950v1)](https://arxiv.org/html/2405.04950v1) | 2024-05-09 | 同一道视觉图问题应区分识别 graph schema 和在正确图上求解的误差。2+2+2=6 | 标准完成 | 仅报告 · 视觉图识别和符号推理的分步诊断 |
| [ADELIE: Aligning Large Language Models on Information Extraction (2405.05008v1)](https://arxiv.org/html/2405.05008v1) | 2024-05-09 | 面向输出形状的结构提取可分开调 SFT 和偏好答案排序，并单验通用回归。2+2+2=6 | 标准完成 | 仅报告 · 结构提取监督与通用能力的有限校验 |
| [XAMPLER: Learning to Retrieve Cross-Lingual In-Context Examples (2405.05116v1)](https://arxiv.org/html/2405.05116v1) | 2024-05-09 | 以目标模型使用候选后的正确性训练跨语示例选择，不能把近邻相似度视作有效上下文。2+2+2=6 | 标准完成 | 仅报告 · 标签、评分模型与语言覆盖的条件 |
| [Air Gap: Protecting Privacy-Conscious Conversational Agents (2405.05175v1)](https://arxiv.org/html/2405.05175v1) | 2024-05-09 | 先以可信用户任务构造最小资料视图，再让它进入对外会话，避免把全部资料交给对外回答组件。2+2+2=6 | 深入完成 | 已有覆盖 · PLATFORM-SECURITY · [实际接收者的可见视图](../../../../books/part-06-ai-infrastructure/72-security.md#最小披露从敏感字段到实际接收者的可见视图) |
| [Conv-Basis: A New Paradigm for Efficient Attention Inference and Gradient Computation in Transformers (2405.05219v1)](https://arxiv.org/html/2405.05219v1) | 2024-05-09 | 仅在小且可辨识的卷积基逼近因果 scores 时，FFT 才改变 attention 计算工作点。2+2+2=6 | 深入完成 | 仅报告 · attention 近似结构与误差域的定点理论证据 |
| [Imagine Flash: Accelerating Emu Diffusion Models with Backward Distillation (2405.05224v1)](https://arxiv.org/html/2405.05224v1) | 2024-05-09 | 少步蒸馏可用停止梯度的学生短轨迹生成监督输入，再分开调整 teacher 目标时点与首步采样。2+3+2=7 | 深入完成 | 仅报告 · Emu 少步蒸馏的自产状态与三个独立消融 |
| [Attention-Driven Training-Free Efficiency Enhancement of Diffusion Models (2405.05252v1)](https://arxiv.org/html/2405.05252v1) | 2024-05-09 | 省去注意力中的部分 token 后还须还原后续卷积要消费的规则空间网格。2+2+2=6 | 标准完成 | 仅报告 · 特定扩散图的重建与时延条件 |
| [You Only Cache Once: Decoder-Decoder Architectures for Language Models (2405.05254v1)](https://arxiv.org/html/2405.05254v1) | 2024-05-09 | 训练时的跨层共享 KV 依赖让提示早位置止于原生 producer，同时保最后输入和后续 Decode 的完整读写。3+3+2=8 | 深入完成 | 整合 · INFER-PREFILL · [阶段感知执行](../../../../books/part-05-inference-system/43-prefill.md#phase-aware-layer-executionprefill-与-decode-不必共享同一计算图) |
| [THRONE: An Object-based Hallucination Benchmark for the Free-form Generations of Large Vision-Language Models (2405.05256v1)](https://arxiv.org/html/2405.05256v1) | 2024-05-09 | 自由描述中的物体误报与指定对象问答分测，负类抽样会改变幻觉指标。2+2+2=6 | 深入完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [缺失与分母](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#缺失重复评分与目标统计量共同决定分母) |
| [Robust deep learning from weakly dependent data (2405.05081v1)](https://arxiv.org/html/2405.05081v1) | 2024-05-09 | 观察相关或标签重尾时，训练样本数、有效样本块数和稳健损失是不同条件。2+2+2=6 | 标准完成 | 仅报告 · 混合假设、尾部矩条件与回归误差 |
| [Is Transductive Learning Equivalent to PAC Learning? (2405.05190v1)](https://arxiv.org/html/2405.05190v1) | 2024-05-09 | 能访问测试输入的 transductive 误差可以支持 PAC 学习，但需要独立验证和样本开销。2+2+2=6 | 标准完成 | 仅报告 · 有界伪度量损失下的样本归约 |
| [Emu: Generative Pretraining in Multimodality (2307.05222v2)](https://arxiv.org/html/2307.05222v2) | 2024-05-09 | Emu 修订增加图文视频交错数据实验，对效果归因仍须分辨额外训练步数。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2307.05222v1) | 深入完成 | 仅报告 · 数据变化与继续训练混杂 |
| [Resprompt: Residual Connection Prompting Advances Multi-Step Reasoning in Large Language Models (2310.04743v2)](https://arxiv.org/html/2310.04743v2) | 2024-05-09 | 修订加入 CSQA/HotpotQA 对照，显示显式中间依赖的收益随题型而变。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2310.04743v1) | 深入完成 | 仅报告 · 有向依赖提示对知识密集题的反证 |
| [Seeking Neural Nuggets: Knowledge Transfer in Large Language Models from a Parametric Perspective (2310.11451v2)](https://arxiv.org/html/2310.11451v2) | 2024-05-09 | 参数敏感度选择补入更大 teacher 与蒸馏参考，迁移效果仍须与所付适配成本分开。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2310.11451v1) | 深入完成 | 仅报告 · 参数选择信号与迁移成本的有限对照 |
| [Secure Transformer Inference Protocol (2312.00025v2)](https://arxiv.org/html/2312.00025v2) | 2024-05-09 | 精确推理和参与方的机密目标需要分别验收，扩展模型支持的证据不自动扩大威胁域。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2312.00025v1) | 深入完成 | 仅报告 · 保留特定参与方假设与防御验证 |
| [Generative Multimodal Models are In-Context Learners (2312.13286v2)](https://arxiv.org/html/2312.13286v2) | 2024-05-09 | 同家族补入带标注的指代表达定位条件，通用与专项模型不可混称。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2312.13286v1) | 深入完成 | 仅报告 · Emu2 grounding 的训练口径和专项对手对照 |
| [Differentially Private Zeroth-Order Methods for Scalable Large Language Model Finetuning (2402.07818v3)](https://arxiv.org/html/2402.07818v3) | 2024-05-09 | 分阶段更新活跃参数的收益取决于固定率刷新、数量增长与保留规则，不能合并归因。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2402.07818v2) | 深入完成 | 仅报告 · DP 噪声下的活跃参数保留和反例 |
| [Conjugate-Gradient-like Based Adaptive Moment Estimation Optimization Algorithm for Deep Learning (2404.01714v2)](https://arxiv.org/html/2404.01714v2) | 2024-05-09 | 同一当前归一化最大值可通过不同次序写出，但进入下一步递推的状态不同。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2404.01714v1) | 深入完成 | 仅报告 · 更新公式的版本差与正文残留冲突 |
| [Locally Differentially Private In-Context Learning (2405.04032v2)](https://arxiv.org/html/2405.04032v2) | 2024-05-09 | v2 补齐 ICL—梯度近似的前提和多次运行的不确定性，标签保护与样本内容仍须分开。重要修订，不重复评分，参照[前版](https://arxiv.org/abs/2405.04032v1) | 深入完成 | 仅报告 · 局部隐私假设、有限方差与已有 ICL 分账 |
| [The Dark Side of Dataset Scaling (2405.04623v1)](https://arxiv.org/html/2405.04623v1) | 2024-05-09 | 在相同图像上分开候选标签和模型族，暴露聚合准确率可能掩盖的有害归类差异。 2+2+2=6 | 标准完成 | 仅报告 · 单一同意采集图像人群与封闭标签的风险诊断 |
| [ZenDB 文档分析 (2405.04674v1)](https://arxiv.org/html/2405.04674v1) | 2024-05-09 | 保留文档模板约束和子树候选，联合评估选择率、访问 token 与多元组抽取。 2+2+2=6 | 标准完成 | 仅报告 · 三个有模板的文档集合与查询人口有限 |
| [TALC (2405.04682v1)](https://arxiv.org/html/2405.04682v1) | 2024-05-09 | 给每段 latent 帧分配对应的文本条件，保同一视频生成对照与独立分段拼接。 2+2+2=6 | 标准完成 | 仅报告 · 显式时间标签和受测视频模型限定 |
| [Molecule-Space (2405.04883v1)](https://arxiv.org/html/2405.04883v1) | 2024-05-09 | 比较对齐后逐模态替代、并行混合及两者组合，保留跨模态得失不同向的反例。 2+2+2=6 | 标准完成 | 仅报告 · 冻结编码器配对与投影数据受限 |
| [GPT-4 裁判与编程反馈复核 (2405.05253v1)](https://arxiv.org/html/2405.05253v1) | 2024-05-09 | 用同一组人工与模型评价比较不同 rubric，对照裁判更宽松和单维一致性。 2+2+2=6 | 标准完成 | 仅报告 · 小规模良性教学反馈与评价者尺度 |
| [Multi-Dimensional Homomorphisms (2405.05118v1)](https://arxiv.org/html/2405.05118v1) | 2024-05-09 | 把多维数据并行操作的索引语义与目标层级上的缓存、切块和线程配置分开，保留自动搜索开销。 2+2+2=6 | 标准完成 | 仅报告 · 单算子的输入、调参与硬件口径 |

## 4. 证据与知识整合

### [OpenAI Model Spec 首次公开稿（2024-05-08 美国公告）](https://cdn.openai.com/spec/model-spec-2024-05-08.html)

原作者初稿与同期公告。OpenAI 作者当期发布帖在 05-08T17:09:13Z，即北京时间 05-09。原公告和 CDN 原文同期快照均实存。初版 §§Objectives/Rules/Defaults 及 Chain of command 把 Platform、Developer、User、Tool 分权，引用与工具输出默认没有指令权，只有授权的高阶指令能委派。原公告说明发布时还未把规范用于现行生产模型的完整行为；Ch74 已把消息/角色与真正授权区分，Ch72 对运行时隔离另有 owner，不替换为现行规范或验收结论。

### [DeepSeek-V2：Transformers 部署样例的兼容更正](https://github.com/deepseek-ai/DeepSeek-V2/commit/cbd18b1e479e1469ce902a6dac6d1bbe67bb3a52)

原项目 main 的公开工件。公开 main push 38222865389 的目标 SHA cbd18b1e479e1469ce902a6dac6d1bbe67bb3a52，05-09T06:27:27Z。README 同时改 device_map auto→sequential 并设 eager attention，权重、实现和模型架构未改。原文只明确旧参数不支持，未分离两项运行作用或证实实际故障。当天原榜 R525 的 2405.04434v1→v2 正文对照未见方法/主表变化，保留版本边界。已有早期 MLA/DeepSeekMoE 证据不重复评分。

### [PoPE: Legendre Orthogonal Polynomials Based Position Encoding for Large Language Models (2405.04585v1)](https://arxiv.org/html/2405.04585v1)

原榜 New #15，2405.04585v1。§§2–4 将原 sinusoidal 基底的坐标分布和数值条件，与正交 Legendre 多项式编码分开推导。Table 1 的 40.7 BLEU 来自单 A4500、10K steps、Multi30K 英德小型 Transformer，本地训练曲线只支持相应模型。不同数据的 WMT 结果不可直接作对照，原文 §6 无大型和长上下文证据。因此报告保留表示基底假设，不以小语料替换通用位置机制。

### [Language Modeling Using Tensor Trains (2405.04590v1)](https://arxiv.org/html/2405.04590v1)

原榜 New #17，2405.04590v1。§4.2 通过逐位相乘的 tensor-train cores 递推前缀概率后归一，§5 分清 TTLM-Large、Tiny 与几类乘法型 RNN 特例。§6/Table 1 与 rank 曲线显示 WikiText-2/PTB 的部分小隐藏维配置优于简单 RNN，最佳对照还随容量和非线性变化。保持相同数据和参数预算才有意义，不能以低秩表示替代现代 Transformer 的规模证据。

### [Towards a Theoretical Understanding of the 'Reversal Curse' via Training Dynamics (2405.04669v1)](https://arxiv.org/html/2405.04669v1)

原榜 New #44，2405.04669v1。§§3、4.1 建立双线性及单层注意力的训练动力学。在三 token 关系句、随机实体表示和简化初始化/更新假设下，拟合已见顺序可以与未见逆序概率仍低并存。§4.2 的 CoT 需要当前构造里可用中间链，§5 实验只对应合成数据与有限模型，不从定理推出现代大模型所有逆向关系失败或解释自然语言泛化。

### [Robust Implementation of Retrieval-Augmented Generation on Edge-based Computing-in-Memory Architectures (2405.04700v1)](https://arxiv.org/html/2405.04700v1)

原榜 New #56，2405.04700v1。§§3.2–3.4 使用显式或隐式构造的对比三元组配合器件噪声感知训练，服务时内存阵列给近似 MIPS；Table 2 设定五档器件变异，Tables 1/3 分别保留任务输出指标与 MIPS，作者还使用 Gemma-2B、Phi-2 等作有限交叉。没有实测端到端服务延迟、功耗或隐私，不能把噪声参数模拟和单环节计算当作真实部署收益。

### [LLMs Can Patch Up Missing Relevance Judgments in Evaluation (2405.04727v1)](https://arxiv.org/html/2405.04727v1)

原榜 New #69，2405.04727v1。§§3–5 在 TREC DL 2019–21 人为压低已评标签覆盖，将人工 qrels 当对照，Table 2 是 90% holes 下 nDCG@10 的系统排名 Kendall τ，不是标签全真。Table 4 的 2023 小对照只含 BM25，不能去除训练暴露。Ch66 已要求识别缺失机制、目标人群与人工复核，保留补标的局部工作点。

### [Exploring Vision Transformers for 3D Human Motion-Language Models with Motion Patches (2405.04771v1)](https://arxiv.org/html/2405.04771v1)

原榜 New #86，2405.04771v1。§3.2 将部位内采样与时间片组合成可以交给 ViT 的 patch，§§4–5 把两种输入、是否图像预训练作为对照。HumanML3D/KIT-ML 的检索受 gallery 构成、文本标签和骨架映射影响，联合配置有效不能单独归因某一因素。正式 [CVPR 稿](https://openaccess.thecvf.com/content/CVPR2024/html/Yu_Exploring_Vision_Transformers_for_3D_Human_Motion-Language_Models_with_Motion_CVPR_2024_paper.html)为六月同族，报告保留本窗精确 v1。

### [Zero-shot LLM-guided Counterfactual Generation for Text (2405.04793v1)](https://arxiv.org/html/2405.04793v1)

原榜 New #97，2405.04793v1。§3 的 FIZLE 将候选编辑建立在任务语义或给定分类模型之上，§§5–6/Table 2/3 分开解释质量与 contrast set 效果。LLM 可产流畅样本但实验分类器响应、语义指标及人工检查各有盲区，生成样本也不能独立确定事实因果。保留多维验收，未见可迁移统一编辑机制。

### [Variational Schr\"odinger Diffusion Models (2405.04795v1)](https://arxiv.org/html/2405.04795v1)

原榜 New #98，2405.04795v1。§§4.1–4.3 构造局部受限前向 variational score，使逆向监督可用解析式近似并省去训练时重复拟合路径。§§5–6 只在给定随机近似条件下收敛至局部最优估计，variational gap 仍在。§7.2/7.3 与 Tables 1–2 以合成形状和 CIFAR-10 展示本配置，实际简化时间相关矩阵；未据 FID 或轨迹较直批准通用 SDE 最优性或训练吞吐。

### [From LLMs to Actions: Latent Codes as Bridges in Hierarchical Robot Control (2405.04798v1)](https://arxiv.org/html/2405.04798v1)

原榜 New #99，2405.04798v1。§III 的 action token 位置藏有可训练向量，由投影连接预训练视觉语言模型与低层策略。§IV/Fig.4/Tables I–II 对 Language Table 与 CALVIN 台架比较直接语言、已微调语言与 latent 接口。数据和高层处理预算仍有差异，latent 不自动取得真实执行权限或解释，报告只采用该台架的接口条件。

### [FlexEControl: Flexible and Efficient Multimodal Control for Text-to-Image Generation (2405.04834v1)](https://arxiv.org/html/2405.04834v1)

原榜 New #119，2405.04834v1。§§2.2–2.3 将低秩权重改动与跨条件加权组合分开。Tables 1–5 的效率、单条件与多条件指标基于作者的 SD 系列及抽取的结构输入，单路优势不保证多路组合。权重与融合共同改变，消融不能替换独立部署费用、空间失配检查或任意组合保证。

### [VisionGraph: Leveraging Large Multimodal Models for Graph Theory Problems in Visual Context (2405.04950v1)](https://arxiv.org/html/2405.04950v1)

原榜 New #168，2405.04950v1。§§2–5/Tables 1/3/4 将边读取与不同图任务分开，并比较先产结构描述再调用程序方法。部分模型的识别或微调改善不能替代求解所需结构完整性，程序正确以图表示和解析成功为前提。图由作者受控渲染，只作为误差分解证据。

### [ADELIE: Aligning Large Language Models on Information Extraction (2405.05008v1)](https://arxiv.org/html/2405.05008v1)

原榜 New #198，2405.05008v1。§§3–4 把开放/闭合集的问法与 schema、答案说明和自动偏好配对分开，固定 LLaMA2 系列后进行 SFT/DPO。Tables 1–4 以及 §6.2 比较专用提取、同梯度步数的一般语料和 DPO 配方，未隔离所有共同数据变化。该检验不认证任意语言、对抗输入或下游结构能执行。

### [XAMPLER: Learning to Retrieve Cross-Lingual In-Context Examples (2405.05116v1)](https://arxiv.org/html/2405.05116v1)

原榜 New #238，2405.05116v1。§§2.2–2.4 以标注集检验每条示例给 MaLA500 做单示例 ICL 的结果，构造 contrastive 正负，再让 Glot500 检索器在英语监督训练后泛化。§3/Table 1 的 176 语言 SIB200 有拉丁与非拉丁切分，目标分类方法及候选池限定；不由跨语平均或 KNN 对照批准新任务的通用选择器。

### [Air Gap: Protecting Privacy-Conscious Conversational Agents (2405.05175v1)](https://arxiv.org/html/2405.05175v1)

原榜 New #269，2405.05175v1。§§4.1–4.2/Fig.6 将只见用户任务及资料库的 minimizer 与只见有限视图的会话模块分开，升级由用户授权。§6/Tables 3–5 的标签依赖合成人物资料、指定模型和场景，困难字段有明显误漏/效用损失。只采用结构上的可见性缩小和有限测量，Ch72 已有本地最小披露、实际接收者与效用回归，不引用攻击内容、不签安全保证。

### [Conv-Basis: A New Paradigm for Efficient Attention Inference and Gradient Computation in Transformers (2405.05219v1)](https://arxiv.org/html/2405.05219v1)

原榜 New #289，2405.05219v1。§§4.2–4.3/Theorem 4.4 用非退化 k 个因果卷积基逼近 masked QK，并分别求归一化与对 V 的乘法，时间 O(k n d log n)，误差随结构逼近项和 V 范数变化。Cor.4.5 任意输入的精确最坏回到二次再乘 log。§5 的训练结论需要各梯度相关矩阵满足附加结构，Fig.1 的 NumPy CPU 微测不是整模型 kernel，也不提供真实长上下文的全层 k 分布。

### [Imagine Flash: Accelerating Emu Diffusion Models with Backward Distillation (2405.05224v1)](https://arxiv.org/html/2405.05224v1)

原榜 New #290，2405.05224v1。§4.1/Fig.3 用从噪声开始的学生去噪前段获得中间状态，并停止它的梯度；§4.2/Fig.4 对学生清洁估计重新加噪到选定 teacher 时点，§4.3 首步 noise correction 则是独立推理改动。§5.5/Table 3，Emu 台架移除 backward distillation 时 FID 35.5→44.2，关闭 noise correction 同为 35.5 但图像色彩有改变。额外 rollout、teacher 和判别器均计费，单一图像基座不证明相同设计泛化到视频或各步时钟。

### [Attention-Driven Training-Free Efficiency Enhancement of Diffusion Models (2405.05252v1)](https://arxiv.org/html/2405.05252v1)

原榜 New #303，2405.05252v1。§3.2 用 self-/cross-attention 排重要度并以相似保留 token 回填，§3.3按去噪阶段调裁剪。§4/Tables 1–2 分别报告预算下 FID/CLIP 和采样延迟，恢复也有开销，第二层启用与否改变实测。回填的是近似表示，未持有所有位置的独立值。仅适用该 SD-XL 等实验路径，不把 FLOPs 减少当一比一提速。

### [You Only Cache Once: Decoder-Decoder Architectures for Language Models (2405.05254v1)](https://arxiv.org/html/2405.05254v1)

原榜 New #305，2405.05254v1。§§2.1–2.3/Eq.2–3/Tables 1–3，Self-Decoder 先形成共享全局 K/V，Cross-Decoder 各层的 query 独立；前 N−1 个 prompt 位置无需运行后段，最后 prompt token 和新 token 使用完整图。§4.4/Figs.6/8/9 的 3B gated retention、H100-80GB 和 32K–1M 测试将 prefill 延迟、显存和包含 generation 的 throughput 分开，部分吞吐来自允许更大 batch。N 增长仍增加全局 KV 和读开销。Ch22 已讲共享结构，Ch43 仅整合阶段边界，并与随后近似跳层方法相接。未复现实测。

### [THRONE: An Object-based Hallucination Benchmark for the Free-form Generations of Large Vision-Language Models (2405.05256v1)](https://arxiv.org/html/2405.05256v1)

原榜 New #306，2405.05256v1。§§3.1–3.2 以中性描述产出评测对象，再用问答模型逐类解析，和对象级标注比较。§5.4/Fig.7 将指定问答改成完整图像和对象人口时，完整 POPE-C 的精度/F1 整体下降；§5.5 同采样用于 THRONE 也高估相应指标。COCO 人审抽样里 THRONE 与 CHAIR 对照精度 96%/91%，不是模型真实幻觉率。分类表、外部 evaluator 和漏标会改变结论，已有 Ch66 对分母/独立 oracle 的原则。

### [Robust deep learning from weakly dependent data (2405.05081v1)](https://arxiv.org/html/2405.05081v1)

原榜 Cross #328，2405.05081v1。§3/Theorems 3.1/3.3 针对 Hölder 目标、有限高阶矩与分别满足强混合或弱依赖条件的稳健回归，误差界接受有效样本量和矩阶的折损。§4/5 的非参数回归和自回归、Huber/绝对损失实验只验证受控重尾数据。一般文本序列不自动满足这些过程假设，不能把近 i.i.d. 的假设域写成所有模型的训练样本定律。

### [Is Transductive Learning Equivalent to PAC Learning? (2405.05190v1)](https://arxiv.org/html/2405.05190v1)

原榜 Cross #334，2405.05190v1。§2.2/Theorems 3–4 用 transductive learner 构造独立评价的候选。在有界伪度量损失下，realizable 可用广义中位数归并，agnostic 须以独立验证选择，损失折算和额外样本不能省略。§2.3/Theorem 8 的近最优结论进一步限于 agnostic 二元分类与 VC 特征，不是一般多类或序列任务的等价训练。

### [Emu: Generative Pretraining in Multimodality (2307.05222v2)](https://arxiv.org/html/2307.05222v2)

原榜 Replacement #377，2307.05222v2。v1 已有统一多模态预测架构，v2 §5.3 新增 MM-Vet 等比较，Appendix A.1.3/Table 6 新增 Emu-7B 交错 video-text。原 7.2K steps 加另 2.4K 图文视频训练，4-shot 部分提升与额外计算不可分离，OKVQA 的无视觉样例设置 43.9→42.3。报告采用新增评价与混杂，模型发布和 Imagine Flash 独立去重。

### [Resprompt: Residual Connection Prompting Advances Multi-Step Reasoning in Large Language Models (2310.04743v2)](https://arxiv.org/html/2310.04743v2)

原榜 Replacement #395，2310.04743v2。v1 已有原 prompting；v2 §3.5 和 Appendix D.9/Table 14 新增相同 4-shot 的常识/多跳检索问答对照。CoT/ResPrompt 在 CSQA 79.0/78.0、HotpotQA EM 37.3/36.3 而 F1 43.2/49.9。不能把不同答题协议混成普适收益，也不将一处反侧当所有知识题无效。

### [Seeking Neural Nuggets: Knowledge Transfer in Large Language Models from a Parametric Perspective (2310.11451v2)](https://arxiv.org/html/2310.11451v2)

原榜 Replacement #400，2310.11451v2。v1 已含 sensitivity-guided submatrix 初始化 LoRA。v2 Appendices A.1–A.5 增补任务敏感度图、LLaMA2 70B→7B、蒸馏对照和时存代价。32 种子样本的任务色图分别归一化，只有可迁移收益的群体对照，不能当知识定位或统一独立因果；不同参数预算和运行量保留。

### [Secure Transformer Inference Protocol (2312.00025v2)](https://arxiv.org/html/2312.00025v2)

原榜 Replacement #416，2312.00025v2。v1 已有三方保护和置换的基本机制。v2 §§4.2–5.3、6、7.2–7.4/Tables 3/5 将非串通、信任、架构和受测推理/效率条件显式列出，并补语言、视觉与 MoE 的支持范围。只保留防御角色、匹配计算条件下的正确性及分项成本，公开有限验证未闭任意协作、侧信道或通用密码学保证。

### [Generative Multimodal Models are In-Context Learners (2312.13286v2)](https://arxiv.org/html/2312.13286v2)

原榜 Replacement #422，2312.13286v2。v1 已有 Emu2 连续视觉统一序列和 controllable generation。v2 §3.2/Table 3 加入 RefCOCO、RefCOCO+、RefCOCOg 的 refer-expression localization 并把专训高质量 grounding 的 CogVLM 另标。视频 QA 49.0/31.4 的陈述沿 v1 不重算；该新增表只支持训练口径内定位，不等扩展生成模型的外部效果。

### [Differentially Private Zeroth-Order Methods for Scalable Large Language Model Finetuning (2402.07818v3)](https://arxiv.org/html/2402.07818v3)

原榜 Replacement #445，2402.07818v3。v2 已有零阶 DP 和随机方向组下的剪枝。v3 §4、Algorithms 3–5、Tables 7–10/Figs.5–6 分开固定 rate 刷新与逐阶段包含早期活跃参数的 incremental policy，RoBERTa-large 上只刷新掩码不给普遍改善。在维度/方向数、任务和隐私预算条件下比较，样本验收不可代真实隐私审计；5 月 10 日原榜的 v4（按下一日原榜）不是本轮证据。

### [Conjugate-Gradient-like Based Adaptive Moment Estimation Optimization Algorithm for Deep Learning (2404.01714v2)](https://arxiv.org/html/2404.01714v2)

原榜 Replacement #471，2404.01714v2。v1 的 Algorithm 2 在偏差校正后取最大且原 v_t 保留未夹值，v2 在修正前把 v_t 与经同系数反缩的上一最大值取最大再修正。这一步使同一输入下的本步校正最大值仍可代数对应，但夹值现在写回递推原状态，故未来更新不再视为等价。§3.1 Eq.15 保留自引用式，§3.2/附录证明不能直接替伪码决定实现。保留版本化和测试提醒，不补作者意图或实测。

### [Locally Differentially Private In-Context Learning (2405.04032v2)](https://arxiv.org/html/2405.04032v2)

原榜 Replacement #515，2405.04032v2。v1 已有局部随机化的核心、分类、分布估计和主表。v2 Appendix A 给 Proposition 3.1 的简化单层近似证明，补模板与四个分类集的六次统计（Tables 5–8）。这提供了核验对象和运行离散程度，未用示例标签的条件保护覆盖输入内容、真实交互、独立性假设或所有模型。

### [The Dark Side of Dataset Scaling (2405.04623v1)](https://arxiv.org/html/2405.04623v1)

原榜 New #31。§§2–2.1/Table 1、§3/Figs. 2、5。比较选定的 OpenCLIP ViT-B/ViT-L、LAION-400M 与 LAION-2B 训练配置，在同一组 597 张已同意用于研究的受控中性图片及 8 个预定标签上观察有害归类差异。不同模型与标签族的变化并不同向。训练语料构成、训练配置和标签菜单未被数据量这个变量单独控制，不能推出扩容造成差异或把聚合行为归到某个个体。FAccT 后续正式发表为同稿的出版角色。

### [ZenDB 文档分析 (2405.04674v1)](https://arxiv.org/html/2405.04674v1)

原榜 New #46。§§3.2–3.3、6/Algorithms 2–3、Table 2。ZenDB 由单文档层级结构及跨文档模板给出候选语义子树，在规划里按选择率和 token 费用调整候选求值顺序，单文档多条记录另有多元组路径。Table 2 用 GPT-4-32k、三类模板化语料的文档/查询比较整文与检索基线。抽取依赖解析、样式和模板覆盖，质量与端到端花费用同一人口复核，不能将 LLM 预测直接等同于精确 SQL。

### [TALC (2405.04682v1)](https://arxiv.org/html/2405.04682v1)

原榜 New #50。§3.1/Fig. 3、§5/Figs. 5–6、Table 1。把场景描述按时间对齐到 latent cross-attention，比较整段合并描述、分场景独立生成再拼接。ModelScope/Lumiere 有只改推理条件的对照，继续训练的同协议对照只在 ModelScope。场景文字遵从、可见连贯、人评图像质量和计算各从实际指标理解。实验预先给场景及时间边界，不能推出任意故事连贯或采样加速。

### [Molecule-Space (2405.04883v1)](https://arxiv.org/html/2405.04883v1)

原榜 New #141。§§3.2–3.4/Tables 5–8。在 ImageBind、InternVL 与两类 CLAP 等配对上，用训练的投影在共享模态替换读出，或加权组合对齐后的表示。Table 6 仅顺序路线的音频到文字在 AudioCaps/Clotho 可更强，带并行组合在给定图文检索上有另一组收益。检索方向、模态与投影训练人口均是接口约束，不能套成免费且全项提升的通用替换，也不涉及分子或科学应用。现行页 v2 保其后到 ICML 通知，采用限定 v1。

### [GPT-4 裁判与编程反馈复核 (2405.05253v1)](https://arxiv.org/html/2405.05253v1)

原榜 New #304。§§3.3、4.1/Tables 1–2。同一组 150 条入门编程反馈由一位专家与 GPT-4 共评三个判断维度。模型裁判总体较宽松，但不同 rubric 的一致性不同。Table 2 上好示例觉察与完整性的 κ 分别为 0.22 与 0.48，Table 1 的打印合计及觉察项和 Table 2 并不完全可复算，因此保两表各自指标，不重新拼成精确总体值。只作为良性教学反馈的评判误差，不能代替单条放行。

### [Multi-Dimensional Homomorphisms (2405.05118v1)](https://arxiv.org/html/2405.05118v1)

原榜 New #240。§§2.3、3.2、4/Figs. 20–23、5.4/Figs. 28–29、6.6、8。输入和输出 view 声明 buffer 与索引集合的关系，计算保持规约语义，再用可调参数决定层级 tile、缓存与线程映射。原论文实测的是 CPU/GPU 上若干 CNN 热算子，对 cuBLAS/cuDNN 等有得有失，可调框架为每种算子、硬件与输入输出条件设置独立的 12 小时调参预算。旧 2016 MDH 只有半形式化且限 OpenCL，本次采用算子/调度分离和跨区域搜索的新增证据。实验边界不包含多算子融合、稀疏输入或模型端到端吞吐。早期 2016 工作与后来的 TOPLAS 短版是不同角色。[作者的出版谱系](https://mdh-lang.org/) · [TOPLAS](https://doi.org/10.1145/3665643)

## 5. 缺口与下一步

以下外部缺口为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。恢复所列必要材料时，只按各项条件定点重开相关来源和当日片段。

- [Google Research 2024 目录](https://research.google/pubs/?category=2024)与 [Meta FAIR 当期研究页](https://web.archive.org/web/20240509002121id_/https://ai.meta.com/research/)已读取可见年度/精选范围。缺的是落到 05-09 自然日的完整研究条目及原始发布日期，尤其没有链接的目录增量无法归属。可接受各自同期可翻页目录、出版上下架记录或作者当日正文，重开 §2 对应来源。
- [Moonshot 早站](https://web.archive.org/web/20240510023631id_/https://www.moonshot.cn/)如上只给入口壳，[智谱研究](https://www.zhipuai.cn/zh/research)近期可见页不足，[Seed](https://seed.bytedance.com/en/public_papers)2024 响应缺实际记录。缺的是 05-09 的可读研究/产品条目与实际时间。同期研究页、可验证接口数据或原作者公告到达后，逐源补差。
- [百度文心技术博客](https://ernie.baidu.com/blog/zh/)与 [MiniMax](https://www.minimax.io/blog)的现有目录或分页参数无法给出 05-09 的完整历史段，能定时的 API/仓库边界仍保留。需当期有效目录或具日生产方一手原文。MiniMax 旧域同时核双语标题去重。
- 腾讯混元整组和已识别同身份按用户停止要求隔离，直接提供获授权原件或明确调整暂停范围时才恢复。

窗外：Meta [#487 最初 PR](https://github.com/meta-llama/llama-cookbook/pull/487) 是北京时间 05-06。它在本窗的 main merge 已按同一机制保留在原始账，不二次评分。[#492](https://github.com/meta-llama/llama-cookbook/pull/492)可见开放为北京时间 05-10，局部 benchmark 指向与样例变动。DP-ZO 的 2402.07818v4 是下一日原榜。确定的窗外事件没有计入当日。

## 6. 复核

复核者：/root/weekly_projects（整日报独立验收），/root（首批准入校准及 Ch43 写前、写后复核）

结论：通过

- 对读同期前、当、后一榜原始回放及当天 New/Cross/Replacement 308/32/221 个独立 ID。逐项对齐全部 37 个家族的日期、原件身份、审阅命题和 Books 处置，其中 35 个论文原件含 8 个重要替换，另有初版 Model Spec 和 DeepSeek-V2 README 的公开事件。核旧版本差额、当前撤回／版本信息、固定来源的实际分页和本窗时界。
- 来源、主题与理由分层复查，包括 ICASSP 同稿 N2、领域与临床 N37/N65/N90、已有工作 N57/N208、设备与数据依赖 N84/N294、C315/C327、出版角色 R356/R359/R415/R448、已知保护范围 R396 和同家族 R525。安全重点 N76/N78/N225/C339 只核定身份与排除依据。其余宽名单按标题、主题和原有处置抽查，无逐项复读结论。原作者据复核补写原榜 #31、46、50、141、240、304，已逐项读回并核对实验限制。Qwen p7 更正 05-11 近邻为 Qwen-Max-0428，千帆 05-09 三条公开变化保留名称／服务角色。
- Ch43 的 INFER-PREFILL 经 `/root` 独立书前、实际写后复核，当前 [YOCO 段](../../../../books/part-05-inference-system/43-prefill.md#phase-aware-layer-executionprefill-与-decode-不必共享同一计算图)仍位于精确训练图和近似 Prefill 跳层分界，且与 Ch22 的共享历史分工衔接。实盘源标 `SF-2024-ARXIV-2405-05254`，原暂存对象 `9ebd6fc19de8957c7a06dbba1767ec3763761f67` 保持。其余覆盖已核 Ch66、Ch72、Ch74 实际段落。
- §5 的外部保留项已隔离，不支撑候选、Books 或覆盖保证。V3、Markdown 相对链接和锚点、Git 工作树与暂存空白检查通过，无本窗可继续执行的待办。
