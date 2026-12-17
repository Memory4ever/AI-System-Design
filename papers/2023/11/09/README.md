# Daily Research — 2023-11-09

**规范：** V3
**窗口：** 2023-11-08 ～ 2023-11-08
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-11T14:25:02+08:00

## 1. 结论

已落 25 个 arXiv New、1 个 Cross、6 个重要修订及 1 个机构工程修复；Nash 已对六个已列修订和 ChatGLM3 #214 给出部分独立回执，New/Cross 和其余来源未独立复核。流水线切分证书不能替代真实推理成本；分组注意力的训练计时不等生成速度，解释一致性也不等因果忠实。ChatGLM3 的复合 demo 新增长度分支和友好返回，未验证 API 契约。未动 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1457 项按 BJT 无本日条；[API 更新账](https://developers.openai.com/api/docs/changelog)夹窗项 11-06/11-30；另实取[两条当窗运行事件及一条窗后](../_sources/daily-20231109/DISCOVERY.md#机构实际切片)。 | 已检查 | 限三份官方切片；当日状态消息未披露成因或补救机制，不把次周复盘当日技术发布。 |
| SRC-ANTHROPIC | Research exact CDX 空；[现站 Research](https://www.anthropic.com/research?e45d281a_page=12)的 12/16 页参数实取相同当代列表。[TPU v5e 合作公告](https://www.prnewswire.com/news-releases/google-announces-expansion-of-ai-partnership-with-anthropic-301981815.html)为 11-08 12:00 ET，即 BJT 11-09 01:00，另 [Claude 2.1](https://www.anthropic.com/news/claude-2-1)是 11-21。 | 未完成 | 具名公告已排除；可继续以现站有效分页/官方日期叶页定点恢复历史 Research。 |
| SRC-GOOGLE-AI | [DeepMind 非拟人角色扮演](https://deepmind.google/research/publications/35223/)索引标 11-08；[五月同核心](https://arxiv.org/abs/2305.16367v1)。[Google Research 月档](https://research.google/blog/2023/11/)12 条，近邻 11-07 AltUp 与 11-09 两条，AltUp 与[一月预印本](https://arxiv.org/abs/2301.13310v1)属同一机制。 | 未完成 | DeepMind 选择目录分页与同期 Publications 实体仍可继续；不能用博客覆盖论文库。 |
| SRC-META-AI | [Publications](https://ai.meta.com/research/publications/) exact CDX 200 空；[官方博客第 7 页](https://ai.meta.com/blog/?page=7)实跨 10-20/11-15，主题含视觉、多模态与 FAIR；另有 Meta 作者 #531 同日修订的具名证据。 | 未完成 | 博客无当日条只限该切片；#531 的具名早公开证据仍按修订停点处理。 |
| SRC-QWEN | [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-11-07&until=2023-11-08)与 [Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-11-07&until=2023-11-08)日期切片均为 0 分组；另实际跨窗核 [14B-Chat、VL-Chat 模型仓](../_sources/daily-20231109/DISCOVERY.md#具名-new-与模型仓续查)，均无该日 main 提交。 | 未完成 | 仅这些分支、发布账和模型仓切片；仍可查厂商官方发布叶页及其它具名产物。 |
| SRC-DEEPSEEK | [Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-07&until=2023-11-08)网页四条，无下一页，按 BJT 均是 11-07；[33B、6.7B Instruct 模型仓](../_sources/daily-20231109/DISCOVERY.md#具名-new-与模型仓续查)各读 27 条，跨窗无当日 main 提交。 | 未完成 | 仅关闭三条分支切片；官网与其它现存具名历史发布路径未查完。 |
| SRC-MOONSHOT | [Cookbook master 定日网页](https://github.com/MoonshotAI/MoonshotAI-Cookbook/commits/master/?since=2023-11-07&until=2023-11-08) 0 分组；[官方博客](https://platform.kimi.com/blog)实读 26 条，最早显示 2024-05-29。 | 未完成 | 当前目录下界晚于历史窗，单分支空不能代替同期长上下文技术原件。 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，未访问。 | 受阻 | 仅在用户明确解除暂停后恢复。 |
| SRC-ZAI | 官网 Research exact CDX 空；[ChatGLM3](https://github.com/THUDM/ChatGLM3/commits/main/?since=2023-11-07&until=2023-11-08)有当窗技术 PR [#214](https://github.com/THUDM/ChatGLM3/pull/214) 与文档 PR [#176](https://github.com/THUDM/ChatGLM3/pull/176)，[CogVLM](https://github.com/THUDM/CogVLM/commits/main/?since=2023-11-07&until=2023-11-08)两条当窗前 README。 | 未完成 | 两个分支证据已读；历史研究页仍可定点恢复。 |
| SRC-BYTEDANCE-SEED | [论文端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)既有 US 11 项/声明 12、CN 无实体；夹窗 SALMONN 10-19/Make Pixels Dance 11-17。[博客端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)两地区都报 0。续试论文 count=2 和 12 仍只回计数。 | 未完成 | 现站计数不等同期发布；后续按缺少的具名记录/网站原始分页恢复，不再把同计数截图作为补齐。 |
| SRC-BAIDU-ERNIE | [ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-11-07&until=2023-11-08)网页日筛 0 分组；[中文博客首页](https://ernie.baidu.com/blog/zh/)实读 6 个 2026 日期。 | 未完成 | 不把当前首屏与单分支当历史全体；继续查可用历史叶页/分页。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记 2025-04 首个开源 MiMo 推理模型。 | 不适用 | 不扩展到小米其它 AI 工作。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog) exact CDX 200 空，目标为 ABAB 模型与训练/部署；[中文入口](https://www.minimaxi.com/blog) 200，实取当前首屏 23 个日期元素，不是历史年档。 | 未完成 | 可继续从具名 ABAB 官方公告或仓履历按日查，不能以当前首屏证明零。 |
| SRC-ARXIV | [原榜与首批记录](../_sources/daily-20231109/DISCOVERY.md)，367 New、43 Cross、267 Replace。 | 未完成 | 其余 New 题摘、Cross 命中及 [后续 Replace](../_sources/daily-20231109/REVISION_REVIEW.md)未全。 |

## 3. 候选与判断

以下仅作者已定点核的拟准入项；不是最终家族数，部分仍有早公开检查。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Orion v1](https://arxiv.org/html/2311.03470v1) | 2023-11-08 | 加密推理映射代价含布局和 bootstrap，不仅局部卷积，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Linear Representation Hypothesis v1](https://arxiv.org/html/2311.03658v1) | 2023-11-08 | 用可分概念的内积统一测量与干预表示的条件，2 + 2 + 3 = 7 | 深入完成 | 暂缓 |
| [Dissecting Runtime Performance v1](https://arxiv.org/pdf/2311.03687v1) | 2023-11-08 | 用形状和测量分层反证单算子效率等于训练时间，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Pipeline Parallelism for DNN Inference v1](https://arxiv.org/pdf/2311.03703v1) | 2023-11-08 | 区分图划分可行上界与给定代价的瓶颈下界，3 + 2 + 2 = 7 | 深入完成 | 暂缓 |
| [RL Fine-tuning Extractability v1](https://arxiv.org/html/2311.04046v1) | 2023-11-08 | 分开可提取性和训练反例对 RL 使用特征的影响，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Rephrase and Respond v1](https://arxiv.org/html/2311.04205v1) | 2023-11-08 | 解耦问题重述与回答并点证改写换意图的风险，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LITE v2](https://arxiv.org/html/2310.18581v2) | 2023-11-08 | 重要修订：同家族新增 13B 的早退 FLOPs 验证；不重复评分 | 深入完成 | 仅报告：计算量不等 decode 墙钟收益 |
| [Atom v2](https://arxiv.org/html/2310.19102v2) | 2023-11-08 | 重要修订：低位宽质量表修数，恶化方向不能用初版替代；不重复评分 | 深入完成 | 仅报告：对应精确实验版本，不是新量化机制 |
| [GQKVA v1](https://arxiv.org/html/2311.03426v1) | 2023-11-08 | Q 与 K/V 分组是两条配置轴，同 ViT 训练中参数、精度与耗时不等幅变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不改生成阶段的分组取舍 |
| [Explanation Uncertainty v1](https://arxiv.org/html/2311.03533v1) | 2023-11-08 | 自报置信与两类解释稳定性分测，再用忠实度代理查反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史评测对照，不等可验证的推理轨迹 |
| [Noisy Pair Corrector v1](https://arxiv.org/html/2311.03798v1) | 2023-11-08 | 把错配检测与软纠正分开，检索指标不随二者一同改善；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索训练的局部噪声处置 |
| [Generative Negative Mining v1](https://arxiv.org/html/2311.03964v1) | 2023-11-08 | 增加图像侧生成难负例；与仅微调 COCO 比能检查匹配语义而非只换数据域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能孤立双向生成的独立增益 |
| [Sequence Continuation Circuits v1](https://arxiv.org/html/2311.04131v1) | 2023-11-08 | 方向不对称的跨任务子图迁移反证“共享头等于共享整条回路”；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限 GPT-2 Small 与三个合成任务 |
| [Shared Invariances v1](https://arxiv.org/html/2311.04166v1) | 2023-11-08 | 固定 reference 上扰动响应的共享程度，反证单报 IID 准确率差足以刻画蒸馏行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限选定扰动与 reference |
| [RMT v4](https://arxiv.org/html/2309.11523v4) | 2023-11-08 | 重要修订：修正同配置分割指标，不能沿用 v3 数值；不重复评分 | 深入完成 | 仅报告：未披露重跑设置 |
| [ChatGLM3 #214](https://github.com/THUDM/ChatGLM3/pull/214) | 2023-11-08 | 复合 demo 在生成前区分配置预算与模型上限，提前返回普通消息；3 + 1 + 1 = 5 | 深入完成 | 仅报告：局部界面正确性，不是新版 API 契约 |
| [HIDA v1](https://arxiv.org/html/2311.03379v1) | 2023-11-08 | 分级 IR 将数据流/节点内并行和存储 bank 分责，保留 FPGA 资源不匹配的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限 HLS 栈与作者负载 |
| [TWIST v1](https://arxiv.org/html/2311.03622v1) | 2023-11-08 | 用模拟器特权状态教师为观测学生提供动态监督，区分交互效率与配对数据、教师训练费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非通用真实闭环结论 |
| [InMeMo v1](https://arxiv.org/html/2311.03648v1) | 2023-11-08 | 冻结骨干时可训练示例边框不是添加越多越好，图像/标签/查询位置有可测反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉特定任务及已测提示位置 |
| [LLM Metrics Prompting v1](https://arxiv.org/html/2311.03754v1) | 2023-11-08 | 评分与解释任务各自校准，加入示例或打分聚合会反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：文本摘要评价的局部对照 |
| [BEQUE v1](https://arxiv.org/html/2311.03758v1) | 2023-11-08 | 用检索器反馈排序改写并分开相关性和新增覆盖，候选数调大并不支配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用业务下的可测权衡 |
| [Meta-Adapter v1](https://arxiv.org/html/2311.03774v1) | 2023-11-08 | 预训练的适配器在部署读取少样本而不更新参数，novel 与 base 类表现需分报；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少样本视觉分类边界 |
| [SFERD v1](https://arxiv.org/html/2311.03830v1) | 2023-11-08 | 蒸馏区分教师和学生的空间拟合，并显示增加训练阶段仍可能降低质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不将 NFE 改写为等墙钟 |
| [FLORA v1](https://arxiv.org/html/2311.03912v1) | 2023-11-08 | 从统一 rank 改为逐算子选 rank，压缩可与动态 token 裁剪共存但精度需另验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：搜索账、FLOPs 与实际部署费用分开 |
| [Explicit Planning v4](https://arxiv.org/html/2303.15714v4) | 2023-11-08 | 重要修订：PrOntoQA 的最终验证输入与结果表改变，保留不同深度的反向对照；不重复评分 | 深入完成 | 仅报告：对比协议改变，非逻辑规划新机制 |
| [BPO v1](https://arxiv.org/html/2311.04155v1) | 2023-11-08 | 冻结回答器，训练独立改写器并用偏好反馈对照普通重写；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不等零训练或等总预算 |
| [OtterHD v1](https://arxiv.org/html/2311.04219v1) | 2023-11-08 | 可变视觉 token 预算带来小目标细节反侧，和训练分辨率及通用基准分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有 Fuyu 架构下的局部评测 |
| [EMMA v1](https://arxiv.org/html/2311.04067v1) | 2023-11-08 | 在同一多模态输出接口表达行动及澄清，是否允许澄清会改变统一与模块方案排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限离线或模拟环境 |
| [Rust Proof Synthesis v1](https://arxiv.org/html/2311.03739v1) | 2023-11-08 | 证据必须分自动通过、约束传播/反馈和人手修正，不能把验证器通过率都算模型能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一般验证评价，不采程序或安全操作 |
| [LD4LG v2](https://arxiv.org/html/2212.09462v2) | 2023-11-08 | 重要修订：同一验证 MAUVE 目标的训练墙钟与多样性、记忆分列，另有序列条件评测；不重复评分 | 深入完成 | 仅报告：原潜扩散机制不重计 |
| [ODE/SDE Training Weight v2](https://arxiv.org/html/2306.02063v2) | 2023-11-08 | 重要修订：新增 CIFAR-10 权重实证，同组总 score-matching loss 接近时 FID 仍可分离；不重复评分 | 深入完成 | 仅报告：不新增 Ch24 通用权重规则 |
| [LRP2 v1](https://arxiv.org/pdf/2311.03788v1) | 2023-11-08 | 将中间层访问事实与输出语言分开，检索正确率与跨语正确集重合也各测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型、定型答案池及择层上界 |
| [Heavy-Tailed Noise v1](https://arxiv.org/html/2311.04161v1) | 2023-11-08 | 对称重尾与非对称余项分开处理，稳健估计的收益取决于梯度调用预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：结构化噪声与凸目标，非通用训练优化器对照 |

## 4. 证据与知识整合

### [Orion v1](https://arxiv.org/html/2311.03470v1)

§III–IV 和 Tables II–III：在加密域里布局、旋转与模数链层级共同决定端到端。ResNet-20 的 H++ 布局卷积 28.9s、快于 P 布局 40.4s，但 bootstrap 144.6s 对 92.0s，总耗时反成 181.4s 对 139.7s；不能单用卷积耗时选方案。模型、CKKS 参数和安全目标不随意混比；是加密视觉推理的受限实例，未做 LLM serving、对抗测试或代码复现，不将 v1 承诺开源写成当窗制品。

### [Linear Representation Hypothesis v1](https://arxiv.org/html/2311.03658v1)

§2 把输出概念方向的测量和输入表示干预分开。§3.1 Theorem 7 要给每一概念配够可分概念，方向可作基，且所选内积满足可分方向正交；没有这些条件不推出二者统一，也不表示训练自动识别唯一因果坐标。§4 Fig 5 用 LLaMA-2 的 27 个概念对比估计内积、欧氏和随机内积；欧氏仍有部分语义结构，本文估计仍有偏离，不能证明所有概念、所有层或模型有此几何。未做代码或实验复现。

Books 写前：拟 `WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 接“表征能读出不等于可干预”与坐标假设，仅在非作者确认该具体理论不已覆盖后由主对话协调；不在 Ch12 重写另一本论证。

### [Dissecting Runtime Performance v1](https://arxiv.org/pdf/2311.03687v1)

Table XII 平均 320 次测量，第一 MLP GEMM 在 Naive 和 Recomputation 的 M 维不同（666 对 10624），后者硬件峰值占比 79.4% 高于 66.6%，但实际算子耗时 3.870ms 对 0.289ms。Table XIII 的正向和反向 GEMM 份额也不同，故不能由效率比直接签总训练节省，更不能套到 decode。仅给模块归因的反例，没有复现栈或服务 SLO。

### [Pipeline Parallelism for DNN Inference v1](https://arxiv.org/pdf/2311.03703v1)

§§3–5 将每阶段计算和分割边的 I/O 放到瓶颈目标；启发式给可行方案，上下界都属于给定图/代价模型。Tables 2–3 的 16 stages 跨生产图几何均值，固定 BRKGA 上边，紧化下界后近似比从 2.175 缩至 1.058；不是两算法上线吞吐差。64 stages 仅给 1.270，精确 MIP 允许 60 min，不能作为实时调度器；输入相关工作量、编译粒度、互联和生产成本估计误差尚需另外验证。

Books 写前：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) 是跨 stage 机制；只建议紧下界的离线诊断套路，不改训练 bubble 定义。若主对话判断长青价值只在编译型推理规划，先协调该唯一 owner；未写。

### [RL Fine-tuning Extractability v1](https://arxiv.org/html/2311.04046v1)

§3–4 将证据频率与 probe MDL 分开，比较只出现真实特征、只出现代理特征、不出现和都出现的验证切片。Appendix D Fig 4 同代理反例比例时，合成任务里易提取的目标获较高 reward，难提取目标则需更多反例；Appendix E 用小 GPT-2 的 MDL 作为 large 的代理，限制外推。只采局部关联与可靠训练验证，不把代理变量或热身设定推广为生产 RLHF 的因果规律。

### [Rephrase and Respond v1](https://arxiv.org/html/2311.04205v1)

§3 的单次和两次模型方案分别承担意图转述与回答；两阶段保原问，不把改写直接当新用户指令。§4 Table 2 有把“月份序号是偶数”错写为“该月天数是偶数”的具体反例，并披露两个数据集对 GPT-3.5 的固定过滤。单模型增 token、多模型增调用，不能把任务准确率写成同预算普遍支配 CoT。仅保报告案例。

### [LITE v2](https://arxiv.org/html/2310.18581v2)

与 [11-01 原候选 v1 的确版](https://arxiv.org/html/2310.18581v1)定点比，v2 Fig. 1 增 13B 曲线，Appendix B.8 Table 4 在四个指令集的模型 FLOPs 减少 43.60%–50.84%，均值 46.35%；§6.5 的 7B 均值 37.86% 是旧证据，不做跨模型无差基线。需保原版中间层训练与置信门槛；计算比依赖生成轨迹、层路径和选定阈值。作者也对照普通指令微调后早退的质量边界，不从模型 FLOPs 推服务墙钟、并发吞吐或这些裁判以外的质量。

### [Atom v2](https://arxiv.org/html/2310.19102v2)

与 [11-01 原候选 v1 的确版](https://arxiv.org/html/2310.19102v1)对读：v2 Table 1 中 7B/13B W3A3 的 WikiText2 PPL 由 12.86/9.10 改为 15.07/9.29；Table 2 的 W4A4 7B 任务平均略升，但 BoolQ 72.05→69.79，且 FP16 表格基准也有修数。不能把全部差额归因于实现改变；Figure 11 仍分实测和基线显存不足时的估计，不把修正质量当新 kernel 或新低位数字。仅给本窗精确审计差额，原机制日期不移。

### [GQKVA v1](https://arxiv.org/html/2311.03426v1)

同期 New #44。§2 让 Q 和 K/V 的共享方式分别变化。§3 Table 1 的 ViT-small 图像分类、六个 V100 32GB GPU、batch 288、300 epochs 下，MHA 为 22.05M / 71.56% / 178.90 ms，GQKVA-3.2 为 18.79M / 70.59% / 175.67 ms；只算表中训练计时降幅约 1.8%，不是参数少约 14.8% 就同幅加速。TPS 由训练 batch 计时得到；该节未指名数据集，也没有 LLM decode、KV cache 带宽或服务 SLO 的对照，精度与计时区间未披露。仅报告。

### [Explanation Uncertainty v1](https://arxiv.org/html/2311.03533v1)

同期 New #70。§3–4 Fig. 4–7 将解释的自报置信、改写同一输入后的解释一致性及重复采样稳定性分开。五个数学/常识数据集上自报置信多偏高；InstructGPT 的 CoT 稳定性与该文忠实度代理在四个数据集上同向，不是五个皆成立。输入改写取十条、模型扰动取五条温度 1 的解释，开销和改写保义本身要付；用输入干预/删除定义的代理不是内部因果轨迹，也不是独立真值或概率校准证书。

### [Noisy Pair Corrector v1](https://arxiv.org/html/2311.03798v1)

同期 New #201。§3 先用正/易负配对的相对困惑度标记疑似错配，再用 EMA 教师给软目标，不能把检测当直接删掉难样本。§4 Table 3 不开 hard negatives 时，只加 correction 的 NQ R@20 从 48.22 到 55.90，StaQC R@3 却从 31.09 到 31.01；加检测及纠正为 77.50 / 33.55。NQ 部分人为设 50% 错配，StaQC 是真实采集噪声代理而非所有 pair 人核；教师、逐步检测及 hard-negative 是额外预算，不能说任何半监督去噪都更好。

### [Generative Negative Mining v1](https://arxiv.org/html/2311.03964v1)

同期 New #263。§3–5 从图片造对照文字之外也从描述生成对照图；过滤合成质量要用额外分割、生成与匹配资源。Table 5 的 Winoground text/image/group：CLIP 30.75/11.0/8.75、单纯 COCO 微调 30.75/12.5/9.5、作者方案 34.25/12.5/10.0。因此 image 这列与 COCO 对照持平，不能用与未微调 CLIP 的差额孤立图像负例的作用。§6 与附录的过滤保留和子类反侧意味着样本难度与预算不同，只作为组成评测的窄证据。

### [Sequence Continuation Circuits v1](https://arxiv.org/html/2311.04131v1)

同期 New #328。§§3–5 用 GPT-2 Small 及三个可继续的短序列任务，把回路保留原子任务表现的约 97% 与跨任务保留值分开。Table 1 的数字回路到月份为 82.43%，反向仅 16.91%；Table 2 的单头去除可让多个任务都退，却不使整条回路等价。消融样本选择、阈值、tokenizer 和同模型任务均限制因果定位，不扩为更复杂序列或更大模型的结构结论。

### [Shared Invariances v1](https://arxiv.org/html/2311.04166v1)

同期 New #346。§3 定义相对参考模型的扰动不变性，分别看硬标签和软概率移动，与对任一替代输入的静态 OOD agreement 不等义。§4 Fig. 3 在 SST-2 固定 BERT reference 时，DistilBERT 相对 BERT 的同义词/拼写扰动共享程度不同，Appendix B 的 AG’s News 给另一观察；不能用同一 IID 分差推所有扰动等价。reference、扰动强度、构造及样本预算都在测量定义中，不能直接推出蒸馏架构的普适因果。

### [RMT v4](https://arxiv.org/html/2309.11523v4)

原榜 #600，[父版 v3](https://arxiv.org/html/2309.11523v3#S4.T7) 与 [v4 Table 7](https://arxiv.org/html/2309.11523v4#S4.T7) 的 ADE20K RMT-B + UperNet 在同一列 83M/1051G 下，mIoU 51.5→52.0；FPN 同家族行 50.4 未变，且其参数和计算预算不同。两版没有把这个数字变更与新训练条件、统计区间或新机制绑定。因此只在同设置引用修正数字，不当成可重现实验或跨配置收益，不重复评分。

### [ChatGLM3 #214](https://github.com/THUDM/ChatGLM3/pull/214)

当窗公开开帖及合并，实际只改 [复合 demo 客户端](https://github.com/THUDM/ChatGLM3/pull/214/files)。在进入模型流生成前，按本地 input tensor 长度区别「超过生成参数但未越模型上限」和「超过模型上限」，两支都返回普通消息、history 并结束。隔离提取确版两个判断：生成上限 8、模型 10 时输入 8 仍进后续路径，9/10 走参数提示，11 走模型上限提示；生成/模型均 10 时输入 10 也不被两支拒绝。这不是上游统一参数验证、不抹掉已写入 history，也不证明含历史 cache/保留输出的总预算或带 typed error 的 API；没有加载模型或跑完整客户端。与 [#93](https://github.com/zai-org/ChatGLM3/pull/93) 的另一路 `utils.py` 裸异常不同。

### [HIDA v1](https://arxiv.org/html/2311.03379v1)

New #17。§§4–7 用层次 IR 表示块间生产/消费，再在节点层分配并行因子与数组分区；银行、计算和合法数据流不能分别选到最优后直接拼接。Table 9 的 HIDA 与 ScaleHLS 以文内 200 MHz 计算各自吞吐，ResNet-18 为 45.4 vs 3.3 samples/s，但与引用的 DNNBuilder 相比，ZFNet 是 90.4 vs 112.2，不能把不同对照的几何均值当统一实机加速。该表另列 LUT/DSP 与 HIDA 编译时间；没测 Transformer 服务及相同资源预算下的跨平台线上吞吐。

### [TWIST v1](https://arxiv.org/html/2311.03622v1)

New #114。§§IV–VI 将模拟器状态可见的教师与只读随机化图像的学生分开，同时在配对数据上对齐隐状态/分布及 imagined rollouts；教师不是部署输入。Table I 的 held-out 模拟 500K 环境步、3 seeds 下，Cup Catch 的 TWIST 856.6±29.6 对朴素 DR 744.3±93.8、对 Asymmetric SAC 873.0±11.1；不是在全部任务击败全部基线。Fig. 5 是两项受控机械臂操作、20 trials/3 seeds，不给通用机器人安全结论；教师、配对渲染和学生的全部计算并未用环境步数抵消。

### [InMeMo v1](https://arxiv.org/html/2311.03648v1)

New #127。§3 只训练输入展示周边的视觉提示，冻结主体模型；随机选示例仍有离线提示训练，不等训练免费。§4 Table 3 的四 fold 分割均值：仅示例图像 42.67，仅查询 40.90，示例图像+标签 43.14，加查询后反到 36.58。Table 1 的检测结果与分割分开。更接近给测试输入加一个条件不代表可叠加收益，作用受任务、冻结视觉模型、训练人口和固定画布限制；不对调用延迟作结论。

### [LLM Metrics Prompting v1](https://arxiv.org/html/2311.03754v1)

New #177。§§4–5 Table 1 在开发集以 Kendall τ 评价摘要打分。Orca-13B 同 human、细粒度、direct 配置，无示例 0.4468，Reason-best 示范 0.4133；把同模板改为 logprob 聚合是 0.4210。作者没有从一个模板的排序结果证明解释忠实；Appendix C Table 9 中优选解释示范降低一类幻觉编码，却提高不一致编码。只采评价配置与得分/解释分责，不把开发集最优作跨任务推广。

### [BEQUE v1](https://arxiv.org/html/2311.03758v1)

New #180。§3 让线下真实搜索栈给改写候选排部分顺序，相关、增量和 hitrate 互有冲突，不让模型自己的写法替代检索验收。Tables 4/6 中候选数 2→5，相关代理 53.3→58.8，但增量 215.6→190.3、hitrate 17.66→17.21；线上 all、covered、long-tail 是不同人群，不能拿长尾增益当全量。报告所述 10 月上线早于论文，但在同日报家族不把部署声明当 11-08 新 rollout；不采用业务外推或同算力收益，额外检索反馈仍计费。

### [Meta-Adapter v1](https://arxiv.org/html/2311.03774v1)

New #189。§3 的残差式适配器先训练，再根据少样本重新读类别向量，不在测试分支每类另做梯度更新。Table 2 的 UCF101 novel 40.09→52.28 而 base 85.17→82.44，限同配置两种适配器；无测试更新不等无离线成本，冻结骨干也不消除 support 读取。[NeurIPS 固定稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/ad48f017e6c3d474caf511208e600459-Paper-Conference.pdf#page=6)实有相同表，PDF 编制字段在 10-18，但不证明当日公开；[作者仓](https://github.com/ArsenalCheng/Meta-Adapter/commits/main/)现存最早提交为 BJT 11-21，也不排除会议稿更早公开。待核具名会议稿的公开时间，不改已确认的 arXiv 当窗公告。

### [SFERD v1](https://arxiv.org/html/2311.03830v1)

New #213。§§3–6 把教师预测和学生拟合分开处理；附加语义梯度预测不是免费。Table 1 的 1-NFE CIFAR-10 下 CD / SFERD-CD FID 8.21/5.31，同列 DFNO 4.12 仍更低；Table 6 的 1/2/4 阶段训练量 32/64/128M 时 FID 16.79/7.54/9.31，更多阶段并不单调。只保选定蒸馏配置和模式质量；NFE 不是计入额外网络的等墙钟、等训练或通用生成结果。

### [FLORA v1](https://arxiv.org/html/2311.03912v1)

New #247。§4 搜不同子层的低秩组合，继承预训练子网并按低秩配置抽样分配训练；不是对任意矩阵选同一 rank。§5 Table 2 的 DeiT-S + DyViT 从 3.4G / 79.6 到叠加 FLORA 的 2.3G / 79.3%，同一模型族中 FLOPs 下降伴精度反侧；不能用两种压缩的降幅相加或当作硬件加速。搜索、再训练、算子形状和实际 kernel 收益无等开销验证。

### [Explicit Planning v4](https://arxiv.org/html/2303.15714v4)

Replacement #493，[v3 Appendix C.6/Table 8](https://arxiv.org/html/2303.15714v3#A3.T8)已有 proof-score 消融和规划机制。[v4 §6.3/C.6 与 Table 8](https://arxiv.org/html/2303.15714v4#A3.T8)的最终 GPT-3.5 复核改读推理路径（v3 写扩展理论）；基线 COT 深度 3 也从 0.57 变 0.72。v4 的 System A modified/original proof score 深度 3 是 0.81/0.79，深度 5 则 0.70/0.74。评价边界和结果的共同变化不能归成同算法普遍提升；可取的同题正式稿 Table 8 仍显示 v3 的旧数字，不推断发布顺序。不使用执行代码，不重复评分。

### [BPO v1](https://arxiv.org/html/2311.04155v1)

New #340。§3–4 冻结最终回答模型，另训 Llama-2-7B 改写器消化反馈数据；不能从标题理解为不训练任何模型或无需额外调用。Table 7 同原 GPT-3.5 对照下，BPO 的四集汇总「胜率减负率」+22.0 点，无反馈改写 +4.6 点，并非 22 点绝对胜率提升；配对裁判、构造与催熟预算限制外推，对目标安全、用户意图不作保证。公开 BPO 仓在同一 BJT 窗已证，不单计技术家族或把下载链接当可用权重，见 [具名日期](../_sources/daily-20231109/DISCOVERY.md#具名日期续查)。

### [OtterHD v1](https://arxiv.org/html/2311.04219v1)

New #367。§§2–4、Tables 1–2：既有 Fuyu 路径支持不同画布，不把无独立视觉编码器当新机制。作者的 512/1024 设置使视觉 token 从 324 到 1225（另有 18/35 个换行标记），MagBench 多选 33.5→37.8，但 POPE 86.1→81.5、MM-Vet 25.1→19.8；表中训练/评估尺寸同时变化，不能说升分辨率单因果。MagBench 只有 166 图、283 问，未给资源配平或线上费用。只收输入预算与细粒度失效的案例。

### [EMMA v1](https://arxiv.org/html/2311.04067v1)

New #305。§§4–6 把行动、澄清和定位接成统一输出，Table 2 的 Alexa Arena 无澄清时模块化/统一分别 33.76/33.26，加入 QA 才变成 35.16/36.81，不能从最优分数断言统一或更多对话总有效。Table 4 的目标定位人口与任务成功率不同，预训练和问答也是可用信息/开销。只采设计对照，不用模拟成功给现实执行可靠性或安全作证。

### [Rust Proof Synthesis v1](https://arxiv.org/html/2311.03739v1)

New #169。仅核良性软件形式验证的评价分母：§5 Table 1 的 110 段中 55 不需证明，18 直接验证、17 需不变量传播、2 需验证反馈、1 两者兼需、16 要人手改；余 1 未验证。模型、形式验证器、辅助步骤和人工最终修正的产物不互换，因此不能拿最终共有的通过数报告模型全自主率。只报告核对口径，不保存程序、重现步骤或漏洞场景。

### [LD4LG v2](https://arxiv.org/html/2212.09462v2)

Replacement #470；[v1](https://arxiv.org/html/2212.09462v1)已有连续语言潜空间和类条件生成。v2 §5.2 / [Table 3](https://arxiv.org/html/2212.09462v2#S5.T4) 在 ROCStories 对比未压缩 BART-Diffusion 与压缩 LD4LG（BART-base）：以未压缩基线的峰值**验证** MAUVE 为同一目标，基线达到目标所需训练墙钟除以 LD4LG 达到该目标所需训练墙钟为 3.86×（表中 1.0×/3.86×），不是解码吞吐、单步算子或端到端服务倍率。表中 PPL 为 46.8/30.6，但 diversity 为 0.424/0.331、memorization 为 0.304/0.441。新增 QQP 的 Random、MBR-5/10、Oracle-5 不共享预算或选择信息，不合并为统一速度；仅报告，不重复评分。

### [ODE/SDE Training Weight v2](https://arxiv.org/html/2306.02063v2)

Replacement #534。[v1 §3.7 与旧附录](https://arxiv.org/pdf/2306.02063v1#page=10)已有不同时刻的脉冲误差使 ODE 与大扩散系数 SDE 的比较反向，也已在 MNIST 对比 data-driven、default、noise-driven 三种训练权重。本次只收 [v2 Appendix I.3](https://arxiv.org/html/2306.02063v2#A9.SS3) 新增的 CIFAR-10 对照：同一 trial、同训练精度内固定初始化及其它超参，noise-driven/data-driven 总 score-matching loss 可接近而 FID 分离；noise-driven 也未一致优于默认权重。不同初始化或精度不拼成单因素比较；FID 是实验中的样本质量指标，不是对真实分布距离或 ODE/SDE 优劣的普适证明。不重新评分；仅报告该增量，不新增 Ch24 权重规则。

### [LRP2 v1](https://arxiv.org/pdf/2311.03788v1)

New #197。§3 的两层偏移先以层内语言均值将表示往英语移动，再往原语言移回，不更新权重但要收集语料估计向量、逐语言搜索插层。mLAMA TREx Table 1 的非英语均值，BLOOM 559M 的检索准确率 18.0→21.7，和英语正确集的交并比 20.4→24.6；mBERT 同两项只有 20.0→20.6、35.2→36.3。不同模型的答项池和打分方法不同；用组内对照。X-FACTR 仅给 mBERT 六语，Table 3 的 ceb 准确率 14.3→15.6，但交并比 25.4→25.3。App. A.4 逐语言试层并报最优，未说明独立择层切分；不能当固定层或开放生成的收益。仅报告。

### [Heavy-Tailed Noise v1](https://arxiv.org/html/2311.04161v1)

Cross #410，主类 math.OC。§2 Assumption 2.1 容许缓慢衰减的对称主项，却限制反对称余项的二阶矩和衰减；§4 Lemma 4.5 的平滑分组均值中位数以分批梯度换有界偏差与方差，§5 再在光滑凸设定中分析截断更新。§6 Fig. 1 是 50 维二次目标、每设置 50 次，横轴为 oracle 调用次数；提议法每步 10 次，基线每步 5 次。对称 Cauchy 下直接中位数路线更省；混合非对称噪声使普通中位数路线被偏差卡住。这是样本预算和噪声结构的设计边界，不是任意重尾、深网非凸或分布式墙钟验证。仅报告。

## 5. 缺口与下一步

- [部分回执](../_sources/daily-20231109/REVISIONS-CALIBRATION.md)只覆盖六个已列修订和 ChatGLM3 #214。#470/#534 正文已按回执收窄，待 Nash 回看改后措辞；New/Cross、未入表修订、高信号排除、其余机构及 Books 不计入本批。候选与排除见 [发现入口](../_sources/daily-20231109/DISCOVERY.md#追加证据排除与交接)。
- [修订停点](../_sources/daily-20231109/REVISION_REVIEW.md#后批父子与具名反证)：#530/#531 的 NeurIPS PDF 已取到同核心，待定点绑定更早公共可见日期，候选未归并前不作外部终态。AWEQ、S-LoRA、#559 及后批相邻版排除均保留原件，但不算 Nash 本批已复核。
- [具名 New 复核点](../_sources/daily-20231109/DISCOVERY.md#具名-new-与模型仓续查)：#349 已用 11-04 BJT 的公开推送和固定 PDF 核实同核心早公开，作为高信号排除待独立复核；#189 已取到与 arXiv 实验相符的会稿，但只确认窗前制稿，仍需可绑定的公开时间。
- [机构实际切片](../_sources/daily-20231109/DISCOVERY.md#机构实际切片)已恢复 GitHub 网页分支和 OpenAI RSS、更新账、运行事件。继续走 §2 各条未完成路径；仍缺的历史实体不当作零结果。Books 的具体可采用主张先报主对话；本作者只写日报与来源记录。

## 6. 复核

已收到非作者 Nash 的[部分独立回执](../_sources/daily-20231109/REVISIONS-CALIBRATION.md)：四项修订（#493/#600/#633/#638）及 ChatGLM3 #214 在回执所列边界内通过；#470/#534 窄准入成立，作者已修正速度分母与确版增量，改后措辞待回看。未覆盖 New/Cross、未入表修订与分层排除、其它来源和共享 Books。此处只转录进度，不签全日结论。
