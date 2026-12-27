# Daily Research — 2023-04-22

**规范：** V3
**窗口：** 2023-04-21 ～ 2023-04-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:24:00+08:00

## 1. 结论

八个家族已完成审阅并通过整日独立复核：六项首次公开、两项重要纠正。Adam 日志将实际更新与诊断比值对齐；图像增强用扩散训练同来源族的近邻真图限制把全部提升归因于生成。两处差额分别整合进 Ch28、Ch27，均通过独立写后复核。Hyena v3 的学习率建议不是新实验，EVAPORATE v2 则明确订正相对摊销方向；其余证据仅采用各自受测的机制或评价边界。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1492 项按 pubDate 转 BJT，本窗无记录。同期 [Research Index 重放](https://web.archive.org/web/20230420235946id_/https://openai.com/research) 200，首面 20 个正文链接，最新显示 03-17。 | 已检查 | News 全本窗，Research 仅 07:59 BJT 快照首面与限日补检。 |
| SRC-ANTHROPIC | [同期 Research 重放](https://web.archive.org/web/20230420220813id_/https://www.anthropic.com/research) 200，16 个独立正文链接含 1 条旧精选；列表最新 03-16。官方域名限日补检未见具名当窗线索。 | 已检查 | 只证早上 06:08 BJT 可见目录，不冒充日终或所有 Research/发布通道。 |
| SRC-GOOGLE-AI | [定日 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-20T16%3A00%3A00Z&published-max=2023-04-21T16%3A00%3A00Z&max-results=50) 1/1 TiDE，BJT 04:26 已读并按时间序列范围排除。官方 Research/DeepMind 域名限日补检不代出版目录。 | 受阻 | 博文完成；论文和独立 DeepMind 日档未恢复。 |
| SRC-META-AI | FAIR 域名日期与模型/多模态主题补检。 | 受阻 | 要求 [Research](https://ai.meta.com/research/) 同期切片或具名原文，不因补检零确认宣称无命中。 |
| SRC-QWEN | [原 04-11 发行人公告](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)证明此时适用。 | 受阻 | 缺当窗可验证公开发布。 |
| SRC-DEEPSEEK | [官方发布目录](https://www.deepseek.com/en/transparency/)和 [首代 Coder 官方仓](https://github.com/deepseek-ai/DeepSeek-Coder)的晚出材料不证明 04-21 来源是否已运行；官网当窗 CDX 首查与重试均超时。 | 受阻 | 需同期原件或能界定该来源起点的官方记录。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)当窗精确 CDX 200/空；消费端发布与平台博客不是同一入口。 | 受阻 | 未恢复能界定当日入口或具名原件的证据。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查原站或替代入口。 | 受阻 | 仅重新授权才恢复。 |
| SRC-ZAI | [ChatGLM-6B REST 主支定日](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-20T16%3A00%3A00Z&until=2023-04-21T15%3A59%3A59Z&per_page=100)首次 TLS 失败、重试 200/空。 | 受阻 | 代码分支时段不代行业 Research；缺同期发布页。 |
| SRC-BYTEDANCE-SEED | [官方年档 US 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 11/11、无续页，PublishDate 换算后无当窗项。 | 已检查 | 仅当前 US 目录，未证旧博客或机构作者先发。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 当窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-20T16%3A00%3A00Z&until=2023-04-21T15%3A59%3A59Z&per_page=100) 200/空。 | 受阻 | 不作为文心全产品/全论文日档，缺具名同期材料。 |
| SRC-XIAOMI-MIMO | [发行人 2025 中报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)明确首个 MiMo 开源推理模型于 2025-04 推出，早于该项目的历史窗不适用。 | 不适用 | 仅判断独立 MiMo 来源，不代小米集团 2023 研究史。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)当日窗口未恢复。 | 受阻 | 缺同期模型／训练／推理报告。 |
| SRC-ARXIV | [CS 日公告三栏](https://web.archive.org/web/20230421074734id_/https://arxiv.org/list/cs/new)1–502（279 New、40 Cross、183 Replacements）；12 类限模型、优化、并行/执行、检索评价、生成与动作主题，题摘筛选和确版纠正[原始记录](../_sources/daily-20230422/DISCOVERY.md)。 | 已检查 | 主题覆盖不表示逐审宽榜；DataCite 只按纸核字段，不替代官方全集或修订公告。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [A Theory on Adam Instability in Large-Scale Machine Learning](https://arxiv.org/pdf/2304.09871v1) | 2023-04-21 | 区分实际 Adam 更新与同状态的诊断比，3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 逐层更新诊断](../../../../books/part-04-training-system/28-pretraining.md#哪些情况下值得引入-m_ls)，写后复核通过 |
| [A data augmentation perspective on diffusion models and retrieval](https://arxiv.org/html/2304.10253v1) | 2023-04-21 | 同来源族近邻真图基线限制生成增强归因，3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 合成数据对照](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)，写后复核通过 |
| [Collaborative Diffusion for Multi-Modal Face Generation and Editing](https://arxiv.org/pdf/2304.10530v1) | 2023-04-21 | 组合已训去噪器的时间、位置和条件权重，2 + 2 + 2 = 6 | 标准完成 | 仅报告：人脸文/掩码及编辑确版案例，不主张通用组合 |
| [Supporting Human-AI Collaboration in Auditing LLMs with LLMs](https://arxiv.org/pdf/2304.09991v1) | 2023-04-21 | 生成测试保可疑项待定、人工解释和验收，2 + 2 + 2 = 6 | 标准完成 | 仅报告：小样本质性界面证据，不改变评估验收标准 |
| [Why Does ChatGPT Fall Short in Answering Questions Faithfully?](https://arxiv.org/pdf/2304.10513v1) | 2023-04-21 | 同任务加实体定位、证据或分解来诊断问答失败，2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者探针是受控 QA 诊断，观测不识别内部能力 |
| [A Latent Space Theory for Emergent Abilities in Large Language Models](https://arxiv.org/html/2304.09960v1#S5) | 2023-04-21 | 区分同一潜在任务在上下文中已可辨识与仍有歧义；2 + 1 + 2 = 5 | 标准完成 | 仅报告：理想生成分布与合成实验，不证明真实模型内部后验 |
| [Hyena Hierarchy: Towards Larger Convolutional Language Models](https://arxiv.org/pdf/2302.10866v3#page=20) | 2023-04-21 | 重要修订：训练终态措辞与学习率建议的限定纠正；不重复评分 | 深入完成 | 仅报告：不改 Ch22 训练配方，修订建议没有匹配实验 |
| [Language Models Enable Simple Systems for Generating Structured Views of Heterogeneous Data Lakes](https://arxiv.org/pdf/2304.09433v2#page=13) | 2023-04-21 | 重要修订：§4.4.1 纠正 `CODE+` 与 `DIRECT` 的成本方向；不重复评分 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 普通抽取算子](../../../../books/part-07-agent/79-planning.md#近似语义算子不能只按执行成本重排)，维持原正确方向 |

## 4. 证据与知识整合

### [A Theory on Adam Instability in Large-Scale Machine Learning](https://arxiv.org/pdf/2304.09871v1)

§§4、6 用同一组保存的 Adam moments 对照实际更新项 `u=m/(sqrt(v)+eps)` 与仅在非零分母处计算的诊断比 `r=m/sqrt(v)`；不把仅读时去掉 `eps` 当作另一轮干预训练。图 2、3 比较 7B/30B/65B/546B 的健康阶段和 65B/546B 的停滞阶段；停滞期间某些层的梯度时间相关性与诊断比分布双峰并存。图 4 两例来自一次 546B 训练，展示梯度与 log perplexity；图 5–10 对照实际更新分布与诊断比，部分层的实际更新可先接近零，梯度上升后又逼近诊断分布，不是全网必然前兆。Table 1 的模型规模、深度、batch 和峰值学习率共变，不能识别单一因果或将相关性当成更新方向余弦的直接观测。§7 干预选项不是经过匹配试验证明的通用修复。[Ch28](../../../../books/part-04-training-system/28-pretraining.md#哪些情况下值得引入-m_ls)新增同状态的比值与实际更新时间对照，`SF-2023-ARXIV-2304-09871`，[独立写后复核通过](../_sources/daily-20230422/BOOKS_POST_CH28_INDEPENDENT.md)。

### [A data augmentation perspective on diffusion models and retrieval](https://arxiv.org/html/2304.10253v1)

§3/Fig. 2 从 ImageNet 训练集 10% 起步，Stable Diffusion 1.4 的提示与个性化增强对比在同来源族 LAION 中检索的 CLIP 类近邻；审美筛选和去重不证明单条图片确实参与过预训练。10 类检索不足，从全组排除。固定每类新增样本计数及 ResNet-50（8×T4、batch 256），新增样本重采样五组估计变异。Table 1：原 10% 57.2±0.2、最好受测扩散 61.2±0.2、检索 62.6±0.1、20% 同域真图 70.2±0.3。§4.5/Fig. 6 两种增广均有部分类别准确率低于不增广组；近邻结果未证明模型只是记忆或合成永远较差。§5 固定增强预算不能外推合成无限扩量；检索要可合法访问来源库、建索引和跨划分去重。[Ch27](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)补入同来源族近邻真图这个归因对照及其费用与失败条件，`SF-2023-ARXIV-2304-10253`，[独立写后复核通过](../_sources/daily-20230422/BOOKS_POST_CH27_INDEPENDENT.md)。

### [Collaborative Diffusion for Multi-Modal Face Generation and Editing](https://arxiv.org/pdf/2304.10530v1)

§3.2 Eq. 7/Algs. 1–2：多单模态分支读同一带噪状态，额外 dynamic diffuser 学习每步、各位置的贡献图；生成时不改基础权重不等无训练，模式是多个基础去噪调用加新网络。§3.3 编辑依 Imagic 做输入特定嵌入和基础分支适配，不能叫零微调。§4/Tables 1–2 用 CelebA-HQ 的文本与 mask，和平均组合 Composable Diffusion（同文/掩码 LDM）及另架构 TediGAN 比较；空间或时间压缩的消融使指标变差，限脸图、CLIP/分割条件代理和 FID，未证所有输入冲突或文本事实可控、首张时延或净成本。Ch24 已按条件角色和跨流协调组织机制，本报告只留这份特定联合采样实验。

### [Supporting Human-AI Collaboration in Auditing LLMs with LLMs](https://arxiv.org/pdf/2304.09991v1)

§3.1 与 Fig. 1 的新界面允许按人工假设定向找候选、整理测试及推迟不确定的标签；模型只供候选，人负责判断。§4.1–4.3 的 6 位产业参与者分做两类任务，结果以质性分析为主；26 个主题不是 26 个独立模型缺陷，也没有同审计员、同模型预算的 AdaTest 对照能隔离改进。保留“未定”是能追溯的状态，不把生成建议、猜中例子或小样本成功等同可发布。只采用良性评价工作流，不复述有风险测试内容；未证明人力、模型调用或总验收成本下降。Ch66 的证据与采用权仍要独立，现有标准不变。

### [Why Does ChatGPT Fall Short in Answering Questions Faithfully?](https://arxiv.org/pdf/2304.10513v1)

§§3–5：200 条 HotpotQA 回复用于人工分类，分别做事实问答、预先询问必要事实再回答，以及有事实时推理；改变提示/对话状态不识别真实参数记忆或唯一因果。§6–7/Tables 4–5 GPT-3.5 对 HotpotQA、BoolQ 各约 1000 题/设置；HotpotQA 原 0.37，直接给 gold 句 0.73、给所在段 0.665；这不是实际检索的可用证据分布，GPT-4 没做同干预组。精细证据、弱关联提示和结构化分解都应分别与同模型同问题比较；评分是参考短答命中，不检逐条出处、下游选择或调用全费。没有可靠证据时保留可核验失败而非报模型掌握内部知识；Ch66 不改评估合约。

### [A Latent Space Theory for Emergent Abilities in Large Language Models](https://arxiv.org/html/2304.09960v1#S5)

v1 §§2–5/Propositions 2–3 假定理想模型准确匹配生成边际，指令与正确示例从同一潜在意图独立抽样；在无歧义的设定，条件预测与已知意图的理想读出相同，额外同类示例不承担进一步消歧的作用。有歧义时作者给出条件界，而不是对真实 LLM 加例后准确率的定律。§8/Fig. 2 的三层约 21M 字符模型以预设潜在意图生成合成语言并测预测条件分布的 KL；更多同意图消息在设定内可缩小歧义组差距，无歧义组原已很小。这不识别真实模型内部后验，也不保证错误、相关或跨任务示例有同样效果。[Ch8 的任务先验与支持](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#任务分布与先验决定程序适用在哪里)已有相应验收边界，采用仅限本报告；v1 不搬用后续 v2 的式 (8) 改写。

### [Hyena Hierarchy: Towards Larger Convolutional Language Models](https://arxiv.org/pdf/2302.10866v3#page=20)

确版 [v2 PDF 第 20 页](https://arxiv.org/pdf/2302.10866v2#page=20)用 “to completion” 描述 The Pile 上 153M 模型的 130B tokens 训练；v3 同页删去该措辞，仍报告 130B tokens、PPL 9.8。两版第 35 页 MultiRC 确认同一 153M/130B 人口。v3 第 20 页新增针对相近规模、Hyena 可用略低于 GPT 学习率的建议，同段又明确本研究两路均用 GPT 标准超参数。它是已报告实验与另行建议的口径纠正，不新增受控学习率比较、训练已收敛证明或 Ch22 调参配方。

### [Language Models Enable Simple Systems for Generating Structured Views of Heterogeneous Data Lakes](https://arxiv.org/pdf/2304.09433v2#page=13)

确版 [v1 PDF 第 13 页](https://arxiv.org/pdf/2304.09433v1#page=13) §4.4.1 将 Figure 3 左图在文档数增长时较有效率的一路写为 `DIRECT`；v2 第 13–14 页改为 `CODE+`，与两版 Figure 3 及 Table 3 一致。`DIRECT` 逐文档付 LLM 调用，`CODE+` 把抽取器合成与弱监督的前置费用分摊给同结构的大量文档；未改变 Table 3 的平均 F1、token 计量或对邮件的适用限制，也不是一次新性能试验。已入 Ch79 的普通离线抽取段采用的是正确方向，保持不改，不外推为墙钟速度或通用盈亏点。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 所列缺失的同期机构研究列表或当日具名原件，仅在可读同期目录或足以核定身份、日期和技术增量的原件出现时定点重开。精确 CDX 空、早时快照和现行目录不用于正面证据、Books 或无遗漏断言。混元仅在用户另行授权后恢复。
- 除上述终态保留项，无本窗可执行待办。[确版纠正、代表排除与机构原件](../_sources/daily-20230422/DISCOVERY.md)保留复查位置；本窗理论不采用下一公告对式 (8) 的修订。

## 6. 复核

复核者：主协调（非报告作者）

结论：通过

[整日独立复核原件](../_sources/daily-20230422/FINAL_INDEPENDENT.md)：核当窗 502 条公告与 8 项实际位置、确版机制和反证、代表排除、两处实际 Books 段及机构缺口的隔离。完成态 V3 与工作区差异检查通过。
