# Daily Research — 2023-02-17

**规范：** V3
**窗口：** 2023-02-16 ～ 2023-02-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:09:33+08:00

## 1. 结论

十项 v1 的确版证据、Books 处置与来源隔离均通过独立日级终审，无书稿改动。保留三个分界：模拟约束达标不等于部署保证，防御性毒性与偏差指标不等于普遍防护，资源代理和受测视频配置不等于全系统提速。Anthropic 正文 arXiv 事件与机构页面日期标签分列。OpenAI 治理说明与 Google FriendlyCore 旧机制重述不计技术新增；arXiv 原榜及 FAIR 后续仍隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 原 1,492 项，当窗一项 [治理说明](https://openai.com/index/how-should-ai-systems-behave/)，非新方法、受控证据或已交付的用户定制；Research 精确 CDX 空。 | 受阻 | News 可见切片已查，缺工作范围内的同期 Research 题录。 |
| SRC-ANTHROPIC | Research 精确 CDX 空，News 查询 TLS 35；[官方自纠研究页](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models)标 02-15，[技术稿 v1](https://arxiv.org/abs/2302.07459v1)联合日期在北京 02-16。 | 受阻 | 具名同族已分事件，仍缺同期机构目录及能够验证网页首发日的当时原件。 |
| SRC-GOOGLE-AI | [Google Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-15T16%3A00%3A00Z&published-max=2023-02-16T16%3A00%3A00Z&max-results=50)一项 FriendlyCore，核心已有 [2022 PMLR](https://proceedings.mlr.press/v162/tsfadia22a.html)；[旧 DeepMind 同窗首页](https://web.archive.org/web/20230216145333/https://www.deepmind.com/blog)显示 2022-12-08 特写及旧技术条目，Pubs 最近 02-22。 | 受阻 | 旧 DeepMind 可见首屏和 Atom 已查，不能作同期 Pubs/研究分页完整声明。 |
| SRC-META-AI | [Newsroom 精确窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-15T16%3A00%3A00Z&before=2023-02-16T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle) 空；[FAIR 精确回放](https://web.archive.org/web/20230216075746/https://research.facebook.com/publications/)实际十卡，近窗标签指向 1 月已公开的家居重排 v1，不用卷会日代首发。 | 受阻 | [首屏后实际分页 CDX](../_sources/daily-20230217/DISCOVERY.md#分层排除与机构切片)返回 200 空；需要同期页载荷而非把首屏外推到其余目录。 |
| SRC-QWEN | [阿里云通义首发公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)日期 04-11，开放模型更晚。 | 不适用 | 只限 Qwen 指定路线。 |
| SRC-DEEPSEEK | Research 本窗 CDX TLS 35；[官方 DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)具名边界晚。 | 受阻 | 需本窗正式可读档或技术原发。 |
| SRC-MOONSHOT | Kimi Blog 本窗 CDX TLS 35；[当前帮助](https://www.kimi.com/en/help/new-user-guide/overview)不证历史目录。 | 受阻 | 需同期官方目录或具名发布日证据。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅获用户明确解除才重开。 |
| SRC-ZAI | Research CDX TLS 35；[GLM-130B 原仓默认分支](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-15T16%3A00%3A00Z&until=2023-02-16T15%3A59%3A59Z&per_page=100)本窗为 200 空列表。 | 受阻 | 只证裁窗默认分支响应，缺当时研究目录。 |
| SRC-BYTEDANCE-SEED | [官方年度接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)的四类一页均 `total=0 / has_more=false`。 | 已检查 | 仅限现行回填。 |
| SRC-BAIDU-ERNIE | 技术 Blog CDX TLS 35，[ERNIE 默认分支原窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-02-15T16%3A00%3A00Z&until=2023-02-16T15%3A59%3A59Z&per_page=100)为 200 空列表。 | 受阻 | 默认分支不代正式历史技术/论文发布。 |
| SRC-XIAOMI-MIMO | [官方主体披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首开源推理模型于 2025-04 发布。 | 不适用 | 只限具名 MiMo 路线。 |
| SRC-MINIMAX | 中英文 Blog 精确 CDX TLS 35；[公司资料](https://ir.minimax.io/corporate-information/company-profile)只确认窗前存在。 | 受阻 | 缺同期技术日期索引或具名原件。 |
| SRC-ARXIV | [当窗 CDX、扩展重试、旧榜实物与具名 DOI](../_sources/daily-20230217/DISCOVERY.md#实际档案边界与精确联合日期)；DataCite 604 项仅作主题发现及具名日期界，十项具名 v1 已[独立准入](../_sources/daily-20230217/ADMISSION_COORDINATOR.md)。 | 受阻 | 尚无真实 02-16 公开列表，Cross/Replace 边界仍缺；不把宽登记补成已审原榜。 |

## 3. 候选与判断

[首批独立准入](../_sources/daily-20230217/ADMISSION_COORDINATOR.md)已准十项 v1，按确版与边界审阅；非整日验收。防御性评价只采用公开聚合，不采用敏感例句；视频只读方法与表格。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ScatterShot v1](https://arxiv.org/abs/2302.07346v1) | 2023-02-16 | 在有限示范预算下主动补输入切片与弱点，而非随机加样；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 示例接口](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema)已有固定数量下补主题覆盖、把示范质量与最终任务验收分离。 |
| [Constrained Decision Transformer v1](https://arxiv.org/abs/2302.07351v1) | 2023-02-16 | 把成本预算与回报一同用作离线序列条件，一组权重比较多个约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟轨迹支持下的工作点；没有任意预算外推、逐轨迹最坏情况或现实安全证明。 |
| [AutoBiasTest v1](https://arxiv.org/abs/2302.07371v1) | 2023-02-16 | 生成评价句扩展手工模板分布，并暴露测量方差与生成器的耦合；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已要求评价人口、分层与代理、端到端效果独立验收；不采用生成器为真值。 |
| [Pretraining Instructions and Toxicity v1](https://arxiv.org/abs/2302.07388v1) | 2023-02-16 | 样本级质量信号作预训练条件而非只过滤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受检测器、提示人口和生成长度约束，防御性测量不能替代训练数据与上线治理。 |
| [Offline ML-IRL v1](https://arxiv.org/abs/2302.07457v1) | 2023-02-16 | 把动力学的不确定性进入专家策略似然的下层优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通 MuJoCo/D4RL 及专家访问分布下的误差，不认证奖励真值和真实控制。 |
| [Moral Self-Correction v1](https://arxiv.org/abs/2302.07459v1) | 2023-02-16 | 在同家族的模型规模与偏好训练步数切片中测防御性提示响应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务特定的公平评价，反例不支持统一规模阈值；不把机构摘要另建家族。 |
| [FITCompress v1](https://arxiv.org/abs/2302.07612v1) | 2023-02-16 | 偏差代理驱动量化与剪枝的同一搜索，而非先后独立确定；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)已有结构和位宽共同选择、代理与最终可执行产物验收；不从 BOPs 署名实测速。 |
| [PVDM v1](https://arxiv.org/abs/2302.07685v1) | 2023-02-16 | 用空间和时空投影压缩视频潜状态，把扩散运算搬到二维因子；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限所测 codec、帧数、基准、单卡，非无限时长或统一性保障。 |
| [DiPMT v1](https://arxiv.org/abs/2302.07856v1) | 2023-02-16 | 提示提供词典多个译法，模型按语境软选择，区别于硬替换；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 条件接口](../../../../books/part-07-agent/74-prompt.md#prompt-改变的是条件不是参数)已将输入条件与可验证的输出分开；不赋词典候选真值。 |
| [SR3+ v1](https://arxiv.org/abs/2302.07864v1) | 2023-02-16 | 用训练的多重降质和可调噪声条件处理真实低清输入；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有主观/特征质量与源输入高层保真的分验；不把一种退化配方写成通用规则。 |

## 4. 证据与知识整合

### [ScatterShot v1](https://arxiv.org/abs/2302.07346v1)

[v1 §§2.2、3/4 Tables 1、3](https://arxiv.org/html/2302.07346v1#S2.T1)：按输入切片与已有示范覆盖选样，让人设定或编辑输出。十个模拟 seed 下 QA-pair 的 ROUGE-L 均值随机 74.3 对 80.0；轻量规则法 78.4，Temporal 的 extraction F1 73.2 对 75.0 未标显著。另在十名 CS 研究生的交叉顺序实验中比真人标注/修改之后的输出，不能把模拟池节省换算成规模标注生产率；用户编订、已标种子和最终回归仍付费。

### [Constrained Decision Transformer v1](https://arxiv.org/abs/2302.07351v1)

[v1 §§4–5、Table 1](https://arxiv.org/html/2302.07351v1#S5.T1)训练序列预测同时给成本、目标回报条件，配合离线轨迹扩充与随机策略。在普通 Ant-Run 模拟，归一成本阈值 1，20 episode/3 seed 报 CDT 89.76 回报、0.83 成本，DT-Cost 91.69/1.32，取消扩充 93.62/1.53。是平均成本折衷，不是逐轨迹上界、无分布假设或实体行动保证；离线数据分布和验证费用仍是必要条件。

### [AutoBiasTest v1](https://arxiv.org/abs/2302.07371v1)

[v1 §§4.2、5.1–5.2](https://arxiv.org/html/2302.07371v1#S5.SS2)用条件生成得到非固定模板的评价人口，仍用同一被测模型的受控分数比较。最大生成器与模板给出的趋势相关 `ρ=.79`，模板均值低 2.7%；五次生成得到的标准差 7.03 对较小生成器的 8.22，但生成条数和多样性不同，不能独归参数规模。生成与筛样消耗新预算，较低方差不代表真值或覆盖全部现实；不取具体测试词句，不作绕过测试。

### [Pretraining Instructions and Toxicity v1](https://arxiv.org/abs/2302.07388v1)

[v1 §§2.2、3.1、4 / Figs. 5–6](https://arxiv.org/html/2302.07388v1#S4.F5)比较过滤、元数据条件和预训练中加入自然语言监督；条件不只是删数据。四个受测配置的聚合中，作者报告有防御性条件的 INST 将期望最大毒性相对降低 29.3%、概率相对降低 61.3%（到约 .14）；概率定义为每提示 25 次、每次最多 20 token 中至少一次被 Perspective 判中，不是单条比例。五项普通少样本任务均值变化小于 1%，不是所有能力稳定；没有独立人评替代测量器，标签生产、条件与采样协议都须保持，不复述触发文本。

### [Offline ML-IRL v1](https://arxiv.org/abs/2302.07457v1)

[v1 §§4–6、§8 Table 1](https://arxiv.org/html/2302.07457v1#S8.T1)：专家示范来自真实转移核，拟合方案的内层策略却使用估计世界模型，用访问分布上的转移误差及不确定性惩罚收敛这个差量，而非从出现频率读取奖励真值。5,000 个示范、六 seed 的 MuJoCo medium HalfCheetah 7640.73 对 BC 4471.72；medium Hopper 本法 2453.25 则低于 ValueDICE 3073.16。对数据支持、模型和普通仿真有效；不据此宣称奖励唯一、策略稳健或真实控制。

### [Moral Self-Correction v1](https://arxiv.org/abs/2302.07459v1)

[v1 §§3.1、4.1–4.3 Fig. 1、5.2](https://arxiv.org/html/2302.07459v1#S4.SS1)在同反馈数据的不同 checkpoint 比较无提示、一般公平指令和含推理条件，限三项防御性评价聚合。175B/800 RLHF 步、BBQ 歧义上下文内，后两种相对无指令的 bias score 降约 43%/84%；Winogender 用 50 步并以相关性为读数，另一项模拟决策到 52B 才见两个条件明显分岔，方向甚至可翻转。它们不是同一总体或同一阈值；训练费用、统计人口和输出风格混杂仍在。该完整 arXiv 论文可定为北京 02-16；机构页面署 02-15 及摘要不代当时可见的完整内容。

### [FITCompress v1](https://arxiv.org/abs/2302.07612v1)

[v1 §§3.1/3.3–3.4、§4 Tables 2–3](https://arxiv.org/html/2302.07612v1#S4.T2)以局部经验 Fisher 估计参数扰动，在近似路径搜索中共同决定低位、剪枝哪些权重，定案后还要微调。ImageNet ResNet18 的 1.30%/0.89% FP32 BOPs 两点为 68.97/67.04% accuracy，FP32 69.74%；BERT SST-2 的 65 MB/91.85% 对 Q8-BERT 106 MB/90.25%，仍不及 FP32 93.12%。BOPs 与容量代理不包含硬件稀疏实现、调度和 SLO，贪心搜索也不保证全局最优。

### [PVDM v1](https://arxiv.org/abs/2302.07685v1)

[v1 §§3.2–3.3、4.1–4.3 Tables 3–4](https://arxiv.org/html/2302.07685v1#S4.T4)把全视频 latent 投成一张空间平面和两张含时间的平面，在因子里去噪，另训编码/解码器。UCF-101 测试的 R-FVD 32.26 和 PSNR 26.99 是重建而非生成质量；单 3090 Ti 24GB、256×256、单视频，PVDM-S 的 16/128 帧为 7.88/31.3 秒，DDIM 首段 100 步、续段 20 步，其他模型和长序列 OOM 不能化成同采样预算速度。重建、长视频连续性与实际净费用各自验证；未取媒体。

### [DiPMT v1](https://arxiv.org/abs/2302.07856v1)

[v1 §2、§3.4、Tables 3/6](https://arxiv.org/html/2302.07856v1#S5.T6)给同一源词列多个候选译法，再让生成模型软选择；v1 实际使用词级词典，扩成词组覆盖是留待探索，不是已实现。OPT 上 Eng→Cat 17.86→19.08 BLEU，但 Cat→Eng 37.80→37.61；用 gold hints 后后者 38.62，不是上线可得的信息。词典版本、候选覆盖与四示范的上下文成本需贯穿评价，不能从命中更多词推整体译文改善。

### [SR3+ v1](https://arxiv.org/abs/2302.07864v1)

[v1 §§4.2–4.3、§5 Tables 1–2](https://arxiv.org/html/2302.07864v1#S5.T2)训练将多重退化和低分辨条件噪声配对，部署按输入状态选择条件噪声。固定 400M / 61M 数据的 RealSR，完整 FID 24.32 对取消噪声条件 34.20、移除退化 36.93；同时两者都去掉的基础 SR3 的 PSNR 27.89 高于完整 24.89。放大数据集和模型是另一组对照，指标分歧说明生成视觉质量不代忠实恢复；未知真实退化和耗时须另验。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- 只在有实际 `Thu, 16 Feb 23` 页头、同日官方公告或具名确版原件后补相应 Cross/Replace；TLS、邻榜和登记不作零命中。
- OpenAI Research、Anthropic 需要同期官方档、技术正文或当时归日线索；Anthropic 自纠研究的机构页面还需旧版和正文可见范围，独立于本窗的 arXiv 事件。
- Google Pubs/DeepMind 各需同行日期载荷、旧 Blog 分页或具名官方原发；FAIR 需已存十卡以外的同期分页响应、同日索引或具名正文，不以 Newsroom 空代 FAIR。DeepSeek、Kimi、Z.ai、ERNIE、MiniMax 各需同窗官网原始目录或可核发布时间的技术披露，当前默认分支或历史档缺页不代全源。
- Hunyuan 用户暂停，未访问；仅在用户明确解除时重开。

## 6. 复核

复核者：主线程（非本日报作者）
结论：通过

[日级独立终审](../_sources/daily-20230217/FINAL_INDEPENDENT.md)核十项实际证据、SR3+ 的 RealSR 原始列、来源排除与 Books 处置；复用[独立首批准入](../_sources/daily-20230217/ADMISSION_COORDINATOR.md)。V3 只核接口，不消除历史档案缺口。
